"""Playwright codegen-style browser flow strengthened with result assertions.

Browser interaction: open /, fill the SMILES textbox, click Search. The
assertions and fixtures make that flow repeatable without a live ChEMBL API.
"""

from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import shutil
import struct
import sys
from threading import Thread
from urllib.parse import parse_qs, urlsplit
import zlib

import pytest
from playwright.sync_api import expect, sync_playwright
from werkzeug.serving import make_server

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as chemistry


BENZOIC_ACID = {
    "pref_name": "BENZOIC ACID",
    "molecule_chembl_id": "CHEMBL541",
    "molecule_type": "Small molecule",
    "molecule_properties": {"full_molformula": "C7H6O2", "full_mwt": "122.12"},
    "molecule_structures": {
        "canonical_smiles": "O=C(O)c1ccccc1",
        "standard_inchi_key": "WPYMKLBDIGXBTP-UHFFFAOYSA-N",
    },
}


def png_chunk(kind, data):
    """Build a PNG chunk with a valid CRC for the command substitute."""
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data)))


PNG = (b"\x89PNG\r\n\x1a\n"
       + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
       + png_chunk(b"IDAT", zlib.compress(b"\x00\xff\x00\x00\xff"))
       + png_chunk(b"IEND", b""))


@contextmanager
def serve(handler):
    """Serve a local HTTP endpoint until the enclosing test finishes."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()


@contextmanager
def serve_flask():
    """Run the application on a local port for HTTP and browser tests."""
    server = make_server("127.0.0.1", 0, chemistry.app, threaded=True)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join(timeout=5)


@pytest.fixture
def web_app(monkeypatch, tmp_path):
    """Use a local ChEMBL-shaped API and command substitutes for stable tests."""
    import json

    searches = []
    commands = []

    class ChEMBLHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            query = parse_qs(urlsplit(self.path).query)
            searches.append(query)
            data = {"molecules": [BENZOIC_ACID, {"pref_name": "SECOND RESULT"}]}
            body = json.dumps(data).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_args):
            pass

    def fake_run(args, **kwargs):
        commands.append(args)
        if args[0] == "obabel":
            assert Path(args[1]).read_text(encoding="utf-8").strip() == "O=C(O)c1ccccc1"
            Path(args[args.index("-O") + 1]).write_text(
                '#include "babel_povray3.inc"\n'
                '#declare mol_0_atoms = sphere { <0,0,0>, 1 };\n'
                '#declare mol_0 = object { mol_0_atoms }\n'
                '#declare mol_0_center = <0,0,0>;\n',
                encoding="utf-8",
            )
        elif args[0] == "povray":
            scene = Path(args[1][2:]).read_text(encoding="utf-8")
            assert "#declare Molecule =" in scene
            assert "object { Molecule }" in scene
            Path(args[2][2:]).write_bytes(PNG)
        else:
            raise AssertionError(f"Unexpected command: {args[0]}")

    monkeypatch.setattr(chemistry.app, "static_folder", str(tmp_path))
    monkeypatch.setattr(chemistry, "IMAGE_DIR", tmp_path / "images")
    monkeypatch.setattr(chemistry, "find_babel_include", lambda: tmp_path)
    monkeypatch.setattr(chemistry.subprocess, "run", fake_run)
    with serve(ChEMBLHandler) as api_url:
        monkeypatch.setattr(chemistry, "API_URL", api_url + "/molecule.json")
        with serve_flask() as base_url:
            yield base_url, searches, commands, tmp_path


@pytest.fixture
def running_app(web_app):
    """Return the Flask URL and recorded backend activity."""
    return web_app


def test_search_api_gets_first_compound_and_saves_png(running_app):
    """Check input, ChEMBL lookup, rendering commands, and image response."""
    import urllib.request
    import json

    base_url, searches, commands, image_root = running_app
    data = json.dumps({"smiles": "O=C(O)c1ccccc1"}).encode("utf-8")
    req = urllib.request.Request(
        base_url + "/api/search", data=data,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req) as response:
        compound = json.load(response)["compound"]
    assert compound["name"] == "BENZOIC ACID"
    assert compound["chembl_id"] == "CHEMBL541"
    assert searches[0]["molecule_structures__canonical_smiles__connectivity"] == ["O=C(O)c1ccccc1"]
    assert [command[0] for command in commands] == ["obabel", "povray"]
    assert (image_root / compound["image_url"].removeprefix("/static/")).read_bytes() == PNG
    with urllib.request.urlopen(base_url + compound["image_url"]) as response:
        assert response.read() == PNG
    with urllib.request.urlopen(req) as response:
        assert json.load(response)["compound"]["chembl_id"] == "CHEMBL541"
    assert len(searches) == 2
    assert [command[0] for command in commands] == ["obabel", "povray"]


def test_invalid_input_and_empty_result(monkeypatch):
    """Reject invalid input and report an unmatched structure."""
    client = chemistry.app.test_client()
    response = client.post("/api/search", json={"smiles": " "})
    assert response.status_code == 400
    assert "Enter a SMILES" in response.json["error"]
    response = client.post("/api/search", json={"smiles": 42})
    assert response.status_code == 400
    monkeypatch.setattr(chemistry, "lookup_molecule", lambda _smiles: None)
    response = client.post("/api/search", json={"smiles": "CCO"})
    assert response.status_code == 404
    assert "No compound" in response.json["error"]


def test_benzoic_acid_in_browser(running_app):
    """Codegen flow: enter SMILES, click Search, inspect result on same page."""
    base_url, searches, commands, _ = running_app
    with sync_playwright() as playwright:
        if not Path(playwright.chromium.executable_path).is_file():
            pytest.skip("Install Chromium with: python -m playwright install chromium")
        browser = playwright.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.goto(base_url + "/")
            page.get_by_role("textbox", name="Chemical structure (SMILES)").fill("O=C(O)c1ccccc1")
            page.get_by_role("button", name="Search").click()
            expect(page.get_by_role("heading", name="BENZOIC ACID")).to_be_visible(timeout=30000)
            expect(page.locator("#details")).to_contain_text("CHEMBL541")
            expect(page.locator("#details")).to_contain_text("C7H6O2")
            expect(page.locator("#details")).to_contain_text("122.12 g/mol")
            image = page.get_by_role("img", name="3D rendering of BENZOIC ACID")
            expect(image).to_be_visible()
            expect(image).to_have_js_property("complete", True)
            assert image.evaluate("image => image.naturalWidth") > 0
            assert page.url == base_url + "/"
            assert searches[0]["molecule_structures__canonical_smiles__connectivity"] == ["O=C(O)c1ccccc1"]
            assert [command[0] for command in commands] == ["obabel", "povray"]
        finally:
            browser.close()


def test_live_render_when_enabled(monkeypatch, tmp_path):
    """Optional check against real ChEMBL, Open Babel, and POV-Ray."""
    if os.getenv("A10_LIVE") != "1":
        pytest.skip("Set A10_LIVE=1 to test real ChEMBL and rendering tools")
    if not shutil.which("obabel") or not shutil.which("povray"):
        pytest.skip("Install obabel and povray for the live render test")
    monkeypatch.setattr(chemistry, "IMAGE_DIR", tmp_path / "images")
    result = chemistry.lookup_molecule("O=C(O)c1ccccc1")
    assert result["molecule_chembl_id"] == "CHEMBL541"
    with chemistry.app.test_request_context():
        url = chemistry.render_molecule(result["molecule_structures"]["canonical_smiles"])
    image = tmp_path / url.removeprefix("/static/")
    assert image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    assert image.stat().st_size > 1000
