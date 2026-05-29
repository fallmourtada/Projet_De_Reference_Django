from django.db import models
from .etudiant import Etudiant
from .formation import Formation
from .annee_academique import AnneeAcademique

class Inscription(models.Model):
    etudiant = models.ForeignKey(
        Etudiant,
        on_delete=models.CASCADE,
        related_name="inscriptions"
    )
    formation = models.ForeignKey(
        Formation,
        on_delete=models.CASCADE,
        related_name="inscriptions"
    )
    annee_academique = models.ForeignKey(
        AnneeAcademique,
        on_delete=models.CASCADE,
        related_name="inscriptions"
    )
    date_inscription = models.DateField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.etudiant} - {self.formation} ({self.annee_academique})"
