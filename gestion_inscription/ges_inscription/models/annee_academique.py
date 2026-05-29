from django.db import models

class AnneeAcademique(models.Model):
    libelle = models.CharField(max_length=20, unique=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.libelle
