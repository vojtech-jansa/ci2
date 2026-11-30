# A08 – ChEMBL SMILES search

This Flask application accepts a chemical structure in SMILES notation and searches the ChEMBL molecule web API for compounds with the same connectivity. It shows the **first** result with its preferred name, ChEMBL ID, molecule type, formula, molecular weight, canonical SMILES, and InChIKey. The form stays on the page for another search. Empty or invalid input, no matches, and service failures display readable messages. The application needs an internet connection to reach ChEMBL.

## Clone the repository

```bash
git clone https://github.com/vojtech-jansa/ci2.git
cd ci2/A08
```

## Create and activate a virtual environment

On Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows (Command Prompt):

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run and use the web page

Start the server in the `A08` directory:

```bash
python app.py
```

Open <http://127.0.0.1:5000/> in your browser. Enter a SMILES string and click **Search**. For the course variant 4 example (benzoic acid), enter `O=C(O)c1ccccc1`. Review the displayed compound information, then replace the SMILES in the same form to make another search. Stop the server with Ctrl+C. To use another local port, run `python app.py 5001` and open <http://127.0.0.1:5001/>.

The program uses only Flask as an external Python package; the ChEMBL request and JSON parsing use the standard library. The API endpoint is documented in the [ChEMBL web services documentation](https://chembl.gitbook.io/chembl-interface-documentation/web-services/chembl-data-web-services).

## Example web page text: benzoic acid

For input `O=C(O)c1ccccc1`, the compound information returned by ChEMBL and shown on the web page is:

```text
BENZOIC ACID
ChEMBL ID: CHEMBL541
Molecule type: Small molecule
Molecular formula: C7H6O2
Molecular weight: 122.12 g/mol
Canonical SMILES: O=C(O)c1ccccc1
Standard InChIKey: WPYMKLBDIGXBTP-UHFFFAOYSA-N
```
