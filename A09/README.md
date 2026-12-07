# A09 – ChEMBL search with a 3D molecule image

This continues the A08 Flask application. The browser has one page at `/`: enter a SMILES structure and press **Search**. JavaScript sends it as JSON to `POST /api/search` without leaving or reloading the page. Flask searches ChEMBL for compounds with the same connectivity and selects the first result. It uses Open Babel (`obabel`) to create a 3D molecular model, renders a PNG with POV-Ray (`povray`), saves the PNG in `static/images/`, and returns JSON with the compound details and image URL. JavaScript replaces the result area on the same page. Repeated searches for the same canonical SMILES reuse the PNG.

## Clone the repository

Use a Linux terminal or Windows Subsystem for Linux (WSL):

```bash
git clone https://github.com/vojtech-jansa/ci2.git
cd ci2/A09
```

## Install system applications

On Debian or Ubuntu, including Ubuntu in WSL:

```bash
sudo apt update
sudo apt install openbabel povray povray-includes python3-venv
```

The Open Babel data files must include `babel_povray3.inc` (normally installed with Open Babel). If your distribution installs this file in a nonstandard place, set `BABEL_DATADIR` to the directory containing it before starting the server. Confirm the commands are available:

```bash
obabel -V
povray -version
```

## Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` installs Flask and its Python dependencies. `obabel` and `povray` are separate system applications installed in the preceding step.

## Run and verify

From `ci2/A09`, with the virtual environment active:

```bash
python app.py
```

Open <http://127.0.0.1:5000/> **on the computer running the server**. In WSL, open this address in your Windows browser. Enter `O=C(O)c1ccccc1` (benzoic acid) and press **Search**. Wait for the first 3D render; the page should show the compound data and its PNG image without navigating away. Replace the SMILES in the form to search again. Generated PNGs are kept in `A09/static/images/` and are excluded from Git. Stop the server with Ctrl+C. Optionally, run `python app.py 5001` to use port 5001 and open <http://127.0.0.1:5001/>.

The browser needs JavaScript, and the server needs internet access to ChEMBL at <https://www.ebi.ac.uk/chembl/api/data/molecule.json>. Invalid SMILES, no matches, and missing render tools appear as messages on the same page.

## Example result: benzoic acid

For `O=C(O)c1ccccc1`, ChEMBL returns the following text in the result area, alongside a generated 3D image:

```text
BENZOIC ACID
ChEMBL ID: CHEMBL541
Molecule type: Small molecule
Molecular formula: C7H6O2
Molecular weight: 122.12 g/mol
Canonical SMILES: O=C(O)c1ccccc1
Standard InChIKey: WPYMKLBDIGXBTP-UHFFFAOYSA-N
```
