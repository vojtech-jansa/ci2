"""Look up the first ChEMBL molecule matching an entered SMILES structure."""

import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from flask import Flask, render_template, request


API_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule.json"
app = Flask(__name__)


class LookupError(Exception):
    """The remote ChEMBL service could not return a usable result."""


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


@app.route("/", methods=["GET", "POST"])
def index():
    """Render the search form and, when submitted, the first match."""
    smiles = request.form.get("smiles", "").strip() if request.method == "POST" else ""
    compound = None
    error = None
    if request.method == "POST":
        if not smiles:
            error = "Enter a SMILES structure."
        elif len(smiles) > 500:
            error = "SMILES must be at most 500 characters long."
        else:
            try:
                result = lookup_molecule(smiles)
                if result is None:
                    error = "No compound was found for this structure."
                else:
                    compound = present_molecule(result)
            except (ValueError, LookupError) as exc:
                error = str(exc)
    return render_template("index.html", smiles=smiles, compound=compound, error=error)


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
