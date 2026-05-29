from django.db import models
from django.conf import settings

class Etudiant(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,  # Pointe vers le modèle User
        on_delete=models.CASCADE,   # Si User supprimé → Etudiant supprimé
        related_name='etudiant'     # user.etudiant pour accéder à l'étudiant
    )
    
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)

#C'est un raccourci pour accéder à etudiant.email au lieu de etudiant.user.email.
    @property
    def email(self):
        return self.user.email

    def __str__(self):
        return f"{self.prenom} {self.nom}"
