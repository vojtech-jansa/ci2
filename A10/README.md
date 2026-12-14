# A10 – Playwright tests for the chemistry web server

This continues the A09 application. The home page accepts a SMILES structure. JavaScript sends it to the Flask API; Flask searches ChEMBL, generates a 3D model with Open Babel, renders a PNG with POV-Ray, and returns the compound data and image URL. The result appears on the same page.

`tests/test_web.py` implements the browser interaction that Playwright codegen records (open the page, fill the SMILES textbox, click Search) as repeatable pytest tests with assertions. The tests check the entered SMILES sent to the backend, the ChEMBL response selected by the backend, the calls to `obabel` and `povray`, the saved and served PNG, and the result and image displayed in the browser. The regular tests use a local ChEMBL-shaped HTTP service and controlled rendering commands, so they do not depend on network availability or a particular molecule conformation. An optional live test checks real ChEMBL and the installed command-line programs.

## Clone the repository

Use a Linux terminal or Windows Subsystem for Linux (WSL):

```bash
git clone https://github.com/vojtech-jansa/ci2.git
cd ci2/A10
```

## Install system applications

On Debian or Ubuntu, including Ubuntu in WSL:

```bash
sudo apt update
sudo apt install openbabel povray povray-includes python3-venv
```

Open Babel must provide `babel_povray3.inc`. If it is installed outside the usual system paths, set `BABEL_DATADIR` to the directory containing that file. Check the commands:

```bash
obabel -V
povray -version
```

## Create a Python virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

The requirements install Flask, pytest and Playwright. The last command installs the browser used by the Playwright test. If Playwright reports missing system libraries, follow its prompt or run `python -m playwright install-deps chromium` with permission to install packages.

## Run the application

With the virtual environment active and while in `ci2/A10`:

```bash
python app.py
```

Open <http://127.0.0.1:5000/> **on the computer running the server** (or in the Windows browser if running the server in WSL). Enter `O=C(O)c1ccccc1` for benzoic acid, press **Search**, and wait for its details and 3D image to appear without leaving the page. Stop the server with Ctrl+C. The app needs internet access to ChEMBL.

## Run the tests

From `ci2/A10`, in the activated virtual environment:

```bash
python -m pytest -q
```

The browser test starts its own local Flask server. You do not need to start `app.py` separately for pytest. If Chromium has not been installed, that browser test is skipped with an installation hint. The live test is skipped by default; to verify a real request and PNG render after installing `obabel` and `povray`, run:

```bash
A10_LIVE=1 python -m pytest -q
```

To record the same interaction yourself using Playwright codegen, start `python app.py` in one terminal and, in another activated terminal, run:

```bash
python -m playwright codegen --target python-pytest http://127.0.0.1:5000/
```

In the opened browser, enter the benzoic acid SMILES and press Search. The generated `goto`, `fill`, and `click` operations correspond to the actions in `tests/test_web.py`; the test adds assertions, controlled server responses, and cleanup.

## Expected example

For `O=C(O)c1ccccc1`, the page shows a generated 3D image and these compound details:

```text
BENZOIC ACID
ChEMBL ID: CHEMBL541
Molecule type: Small molecule
Molecular formula: C7H6O2
Molecular weight: 122.12 g/mol
Canonical SMILES: O=C(O)c1ccccc1
Standard InChIKey: WPYMKLBDIGXBTP-UHFFFAOYSA-N
```
