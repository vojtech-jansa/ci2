"""Serve a one-page ChEMBL search with a generated 3D molecule image."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from flask import Flask, jsonify, render_template, request, url_for


API_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule.json"
app = Flask(__name__)
IMAGE_DIR = Path(app.static_folder) / "images"


class LookupError(Exception):
    """The remote ChEMBL service could not return a usable result."""


class ImageError(Exception):
    """The local structure renderer could not produce an image."""


def lookup_molecule(smiles):
    """Return the first connectivity match, or None when there is no match."""
    query = urlencode({
        "molecule_structures__canonical_smiles__connectivity": smiles,
        "limit": 1,
    })
    req = Request(f"{API_URL}?{query}", headers={"Accept": "application/json"})
    try:
        with urlopen(req, timeout=15) as response:
            data = json.load(response)
    except HTTPError as exc:
        if exc.code == 400:
            raise ValueError("ChEMBL could not parse this SMILES structure.") from exc
        raise LookupError("ChEMBL is unavailable. Please try again later.") from exc
    except (URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
        raise LookupError("ChEMBL is unavailable. Please try again later.") from exc

    molecules = data.get("molecules", [])
    return molecules[0] if molecules else None


def present_molecule(molecule):
    """Select readable fields from a ChEMBL molecule record."""
    properties = molecule.get("molecule_properties") or {}
    structures = molecule.get("molecule_structures") or {}
    chembl_id = molecule.get("molecule_chembl_id")
    return {
        "name": molecule.get("pref_name") or "Unnamed compound",
        "chembl_id": chembl_id,
        "url": f"https://www.ebi.ac.uk/chembl/explore/compound/{chembl_id}",
        "type": molecule.get("molecule_type"),
        "formula": properties.get("full_molformula"),
        "weight": properties.get("full_mwt"),
        "smiles": structures.get("canonical_smiles"),
        "inchi_key": structures.get("standard_inchi_key"),
    }


def find_babel_include():
    """Locate the POV-Ray definitions installed alongside Open Babel."""
    roots = [
        os.environ.get("BABEL_DATADIR"),
        os.environ.get("CONDA_PREFIX"),
        "/usr/share/openbabel", "/usr/local/share/openbabel",
        "/usr/share", "/usr/local/share",
    ]
    for root in filter(None, roots):
        root = Path(root)
        candidates = [root, root / "share" / "openbabel"]
        for base in candidates:
            if (base / "babel_povray3.inc").is_file():
                return base
            for path in base.glob("*/babel_povray3.inc"):
                return path.parent
    raise ImageError("Open Babel's babel_povray3.inc was not found. Install Open Babel's data files.")


def make_scene(pov_text):
    """Keep Open Babel's molecule definitions and add a centered camera."""
    start = pov_text.find('#include "babel_povray3.inc"')
    marker = "#declare mol_0_center ="
    end = pov_text.find(";", pov_text.find(marker, start))
    if start < 0 or end < 0 or marker not in pov_text[start:end]:
        raise ImageError("Open Babel did not produce a usable POV-Ray model.")
    model = pov_text[start:end + 1]
    return (
        "#version 3.7;\n"
        "global_settings { assumed_gamma 1.0 }\n"
        + model + "\n"
        "#declare Center = (min_extent(mol_0_atoms) + max_extent(mol_0_atoms))/2;\n"
        "#declare Molecule = object { mol_0 translate -Center rotate <20,30,0> }\n"
        "#declare Low = min_extent(Molecule);\n"
        "#declare High = max_extent(Molecule);\n"
        "#declare Span = max(High.x-Low.x, High.y-Low.y) + 2;\n"
        "background { color srgb <0.96,0.97,1> }\n"
        "camera { orthographic location <0,0,-30> look_at <0,0,0> "
        "right Span*x up Span*y }\n"
        "light_source { <-10,12,-20> color rgb <0.9,0.9,0.9> }\n"
        "light_source { <10,-8,-10> color rgb <0.4,0.4,0.4> }\n"
        "object { Molecule }\n"
    )


def render_molecule(smiles):
    """Generate and cache a PNG from canonical SMILES using obabel and povray."""
    image_name = hashlib.sha256(smiles.encode("utf-8")).hexdigest() + ".png"
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    image_path = IMAGE_DIR / image_name
    if image_path.is_file():
        return url_for("static", filename=f"images/{image_name}")

    include_dir = find_babel_include()
    with TemporaryDirectory(prefix="render-", dir=IMAGE_DIR) as directory:
        work = Path(directory)
        smiles_file = work / "molecule.smi"
        model_file = work / "molecule.pov"
        scene_file = work / "scene.pov"
        output_file = work / "result.png"
        smiles_file.write_text(smiles + "\n", encoding="utf-8")
        try:
            subprocess.run(
                ["obabel", str(smiles_file), "-O", str(model_file), "--gen3D"],
                check=True, capture_output=True, timeout=60,
                env={**os.environ, "OMP_NUM_THREADS": "1"},
            )
            scene_file.write_text(make_scene(model_file.read_text(encoding="utf-8")), encoding="utf-8")
            subprocess.run(
                ["povray", f"+I{scene_file}", f"+O{output_file}",
                 f"+L{include_dir}", "+W600", "+H600", "+FN", "+A", "-D"],
                check=True, capture_output=True, timeout=60, cwd=work,
            )
        except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
            raise ImageError("Could not render the molecule. Check that obabel, povray and their data files are installed.") from exc
        if not output_file.is_file() or output_file.stat().st_size == 0:
            raise ImageError("POV-Ray did not create an image.")
        output_file.replace(image_path)
    return url_for("static", filename=f"images/{image_name}")


@app.get("/")
def index():
    """Render the only browser page."""
    return render_template("index.html")


@app.post("/api/search")
def search():
    """Respond with first-match ChEMBL data and the generated PNG URL."""
    body = request.get_json(silent=True) or {}
    smiles = body.get("smiles", "")
    if not isinstance(smiles, str):
        return jsonify(error="SMILES must be text."), 400
    smiles = smiles.strip()
    if not smiles:
        return jsonify(error="Enter a SMILES structure."), 400
    if len(smiles) > 500:
        return jsonify(error="SMILES must be at most 500 characters long."), 400
    try:
        molecule = lookup_molecule(smiles)
        if molecule is None:
            return jsonify(error="No compound was found for this structure."), 404
        compound = present_molecule(molecule)
        if not compound["smiles"]:
            raise ImageError("ChEMBL did not provide a structure to render.")
        compound["image_url"] = render_molecule(compound["smiles"])
        return jsonify(compound=compound)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    except LookupError as exc:
        return jsonify(error=str(exc)), 502
    except ImageError as exc:
        return jsonify(error=str(exc)), 503


def main(argv):
    """Start the local development server with an optional port argument."""
    if len(argv) > 1:
        raise ValueError("Usage: python app.py [port]")
    port = int(argv[0]) if argv else 5000
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    app.run(host="127.0.0.1", port=port)


if __name__ == "__main__":
    main(sys.argv[1:])
