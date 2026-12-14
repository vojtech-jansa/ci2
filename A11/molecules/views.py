"""Home, ChEMBL lookup, and POV-Ray image pages."""

from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .forms import SmilesForm
from .models import SmilesSubmission
from . import services


def home(request):
    """Explain and link to both chemistry features."""
    return render(request, "molecules/home.html")


@require_http_methods(["GET", "POST"])
def chembl(request):
    """Log every received SMILES, then show the first ChEMBL match."""
    form = SmilesForm(request.POST if request.method == "POST" else None)
    compound = None
    message = None
    if request.method == "POST":
        SmilesSubmission.objects.create(smiles=request.POST.get("smiles", ""))
        if form.is_valid():
            try:
                molecule = services.lookup_molecule(form.cleaned_data["smiles"])
                if molecule is None:
                    message = "No compound was found for this structure."
                else:
                    compound = services.present_molecule(molecule)
            except (ValueError, services.LookupError) as exc:
                message = str(exc)
    return render(request, "molecules/chembl.html", {
        "form": form, "compound": compound, "message": message,
    })


@require_http_methods(["GET", "POST"])
def povray(request):
    """Render submitted SMILES as a static PNG and show it on this page."""
    form = SmilesForm(request.POST if request.method == "POST" else None)
    image_url = None
    message = None
    if request.method == "POST" and form.is_valid():
        try:
            image_url = services.render_molecule(form.cleaned_data["smiles"])
        except services.ImageError as exc:
            message = str(exc)
    return render(request, "molecules/povray.html", {
        "form": form, "image_url": image_url, "message": message,
    })
