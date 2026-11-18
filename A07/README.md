# A07 – Four glycine molecules

Variant 4 places four copies of a glycine molecule at the vertices of a square. Open Babel generates the 3D geometry from the SMILES string `NCC(=O)O` in `gly.smi`. The main scene, `gly4.pov`, includes the converted `gly.pov` model and places its copies at `(±2.7, ±2.7, 0)`. An orthographic camera looks straight at the square.

## Clone the repository

```bash
git clone https://github.com/vojtech-jansa/ci2.git
cd ci2/A07
```

## Create and activate the environment

Run these commands in a Linux shell with Conda available. On Windows, use a Linux shell in WSL with Conda installed inside WSL.

```bash
conda create -n a07 --override-channels -c conda-forge openbabel=3.1.1 povray=3.7.0.10
conda activate a07
```

On Debian 13, you can also use the system packages:

```bash
sudo apt install openbabel povray povray-includes
```

## Convert SMILES to a POV-Ray model

```bash
OMP_NUM_THREADS=1 obabel gly.smi -O gly-raw.pov --gen3D &&
sed -n '/^#include "babel_povray3\.inc"/,/^#declare mol_0_center = / {
  /^#version /d
  /^#render /d
  /^\/\/Use PovRay/d
  /^\/\/Print name/d
  p
}' gly-raw.pov > gly.pov &&
rm gly-raw.pov
```

The `sed` command keeps the molecular model and its include directive while removing the standalone camera, lights, and molecule placement from the Open Babel export. The [Open Babel include](https://github.com/openbabel/openbabel/blob/master/data/babel_povray3.inc) supplies the atom and bond definitions. Its license is included in `COPYING.openbabel`.

## Render the scene

With the environment active, run:

```bash
povray +L"$CONDA_PREFIX/share/povray-3.7/include" +Igly4.pov +Ogly4.png +W768 +H768 +FN +A -D
```

With the Debian system packages, use:

```bash
povray +L/usr/share/povray-3.7/include +Igly4.pov +Ogly4.png +W768 +H768 +FN +A -D
```

Open `gly4.png` to verify that one glycine molecule appears at each corner. You can render the committed model directly to reproduce its geometry. Running `--gen3D` again may generate a different glycine conformation.
