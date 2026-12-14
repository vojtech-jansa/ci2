# A11 – Django chemistry site

This Django project has three template-based pages. The **Home** page welcomes the user and links to the two functions. **ChEMBL** accepts SMILES, retrieves the first compound with the same connectivity from the ChEMBL API, and displays its information. Every submitted ChEMBL form creates a SQLite record containing the SMILES exactly as received and its receipt time, including submissions with invalid input. **POV-Ray** accepts SMILES separately, uses Open Babel to generate 3D coordinates and a POV-Ray molecular model, renders a PNG with POV-Ray, and displays the generated image as a Django static file. All three pages share a base template with a header and navigation menu; the individual page templates supply the main content.

## Clone the repository

On Linux, or in a Linux terminal under Windows Subsystem for Linux (WSL):

```bash
git clone https://github.com/vojtech-jansa/ci2.git
cd ci2/A11
```

## Install system applications

On Debian or Ubuntu (including Ubuntu under WSL):

```bash
sudo apt update
sudo apt install python3 python3-venv openbabel povray povray-includes
```

Check that both rendering programs are installed:

```bash
obabel -V
povray -version
```

Open Babel must provide `babel_povray3.inc`. If your installation keeps it in a nonstandard place, set `BABEL_DATADIR` to the directory containing that file before starting Django. The server needs internet access to reach the ChEMBL API for the ChEMBL page.

## Create a virtual environment

From `ci2/A11`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` installs Django and its Python dependencies. Open Babel and POV-Ray are system applications installed in the preceding step.

## Set up the database and run the server

```bash
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> on the computer running the server (in your Windows browser if running Django under WSL). The menu links to **Home**, **ChEMBL**, and **POV-Ray**. On the ChEMBL page, submit `O=C(O)c1ccccc1` to look up benzoic acid; a timestamped submission is saved in `db.sqlite3`. On the POV-Ray page, submit the same SMILES to see its 3D image. The first render may take a little time. Generated PNGs are kept under `molecules/static/molecules/generated/` and are excluded from Git. Stop the server with Ctrl+C.

These static images are served by Django's development server in this assignment. To inspect the saved submissions locally, use `python manage.py shell` and run `from molecules.models import SmilesSubmission; print(list(SmilesSubmission.objects.values("smiles", "received_at")))`.

## Run the tests

```bash
python manage.py test molecules
python manage.py check
```

The tests cover all three pages, the shared menu, ChEMBL results and timestamped submission records, validation, and image generation and caching. The tests replace external ChEMBL and rendering commands with controlled results so they work without network access or the command-line programs. Run the server as described above to verify real ChEMBL requests and POV-Ray output on your computer.

## Example: benzoic acid (course number 4)

For `O=C(O)c1ccccc1`, the ChEMBL page displays:

```text
BENZOIC ACID
ChEMBL ID: CHEMBL541
Molecule type: Small molecule
Molecular formula: C7H6O2
Molecular weight: 122.12 g/mol
Canonical SMILES: O=C(O)c1ccccc1
Standard InChIKey: WPYMKLBDIGXBTP-UHFFFAOYSA-N
```
