"""Check page inheritance, ChEMBL logging, and static image generation."""

import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.staticfiles import finders
from django.test import TestCase, override_settings
from django.utils import timezone

from .models import SmilesSubmission
from . import services


BENZOIC_ACID = {
    "pref_name": "BENZOIC ACID", "molecule_chembl_id": "CHEMBL541",
    "molecule_type": "Small molecule",
    "molecule_properties": {"full_molformula": "C7H6O2", "full_mwt": "122.12"},
    "molecule_structures": {
        "canonical_smiles": "O=C(O)c1ccccc1",
        "standard_inchi_key": "WPYMKLBDIGXBTP-UHFFFAOYSA-N",
    },
}


class ChemistryPagesTests(TestCase):
    def test_home_and_forms_have_shared_menu(self):
        for route in ("/", "/chembl/", "/povray/"):
            response = self.client.get(route)
            self.assertEqual(response.status_code, 200)
            for destination in ('href="/"', 'href="/chembl/"', 'href="/povray/"'):
                self.assertContains(response, destination)
        self.assertContains(self.client.get("/"), "Welcome")

    @patch("molecules.views.services.lookup_molecule", return_value=BENZOIC_ACID)
    def test_chembl_search_logs_received_smiles_and_displays_first_match(self, lookup):
        before = timezone.now()
        response = self.client.post("/chembl/", {"smiles": "  O=C(O)c1ccccc1  "})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BENZOIC ACID")
        self.assertContains(response, "CHEMBL541")
        self.assertContains(response, "C7H6O2")
        lookup.assert_called_once_with("O=C(O)c1ccccc1")
        saved = SmilesSubmission.objects.get()
        self.assertEqual(saved.smiles, "  O=C(O)c1ccccc1  ")
        self.assertLessEqual(before, saved.received_at)
        self.assertLessEqual(saved.received_at, timezone.now())

    @patch("molecules.views.services.lookup_molecule", return_value=None)
    def test_no_match_is_still_logged(self, lookup):
        response = self.client.post("/chembl/", {"smiles": "CCO"})
        self.assertContains(response, "No compound was found")
        lookup.assert_called_once_with("CCO")
        self.assertEqual(SmilesSubmission.objects.get().smiles, "CCO")

    @patch("molecules.views.services.lookup_molecule")
    def test_blank_submission_is_logged_without_querying_chembl(self, lookup):
        response = self.client.post("/chembl/", {"smiles": ""})
        self.assertContains(response, "This field is required")
        self.assertEqual(SmilesSubmission.objects.get().smiles, "")
        lookup.assert_not_called()

    def test_povray_generates_an_image_in_static_files(self):
        commands = []

        def fake_run(args, **_kwargs):
            commands.append(args)
            if args[0] == "obabel":
                self.assertEqual(Path(args[1]).read_text().strip(), "O=C(O)c1ccccc1")
                Path(args[args.index("-O") + 1]).write_text(
                    '#include "babel_povray3.inc"\n'
                    '#declare mol_0_atoms = sphere { <0,0,0>, 1 };\n'
                    '#declare mol_0 = object { mol_0_atoms }\n'
                    '#declare mol_0_center = <0,0,0>;\n', encoding="utf-8",
                )
            elif args[0] == "povray":
                scene = Path(args[1][2:]).read_text()
                self.assertIn("object { Molecule }", scene)
                Path(args[2][2:]).write_bytes(b"\x89PNG\r\n\x1a\nrendered")
            else:
                self.fail(f"Unexpected command: {args[0]}")

        with TemporaryDirectory() as temp_dir:
            static_root = Path(temp_dir)
            images = static_root / "molecules" / "generated"
            with override_settings(STATICFILES_DIRS=[static_root]), \
                 patch.object(services, "IMAGE_DIR", images), \
                 patch.object(services, "find_babel_include", return_value=static_root), \
                 patch.object(services.subprocess, "run", side_effect=fake_run):
                response = self.client.post("/povray/", {"smiles": "O=C(O)c1ccccc1"})
                image_name = hashlib.sha256(b"O=C(O)c1ccccc1").hexdigest() + ".png"
                image = images / image_name
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, f'/static/molecules/generated/{image_name}')
                self.assertEqual(image.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(finders.find(f"molecules/generated/{image_name}"), str(image))
                self.assertEqual([command[0] for command in commands], ["obabel", "povray"])
                self.client.post("/povray/", {"smiles": "O=C(O)c1ccccc1"})
                self.assertEqual(len(commands), 2)  # Cached PNG on the second request.
                self.assertEqual(SmilesSubmission.objects.count(), 0)

    def test_invalid_povray_input_is_not_rendered(self):
        with patch("molecules.views.services.render_molecule") as render:
            response = self.client.post("/povray/", {"smiles": ""})
            self.assertContains(response, "This field is required")
            render.assert_not_called()
