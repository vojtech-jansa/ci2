"""Keep every received ChEMBL form submission with its arrival time."""

from django.db import models


class SmilesSubmission(models.Model):
    smiles = models.TextField()
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.smiles} ({self.received_at:%Y-%m-%d %H:%M:%S})"
