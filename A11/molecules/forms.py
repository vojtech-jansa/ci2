"""Input validation shared by both molecule forms."""

from django import forms


class SmilesForm(forms.Form):
    smiles = forms.CharField(
        label="Chemical structure (SMILES)", max_length=500,
        widget=forms.TextInput(attrs={"placeholder": "O=C(O)c1ccccc1"}),
    )
