from django.db import transaction
from django.shortcuts import get_object_or_404

from ges_inscription.models.etudiant import Etudiant
from ges_inscription.models.user import User


class EtudiantService:

    # @staticmethod
    # def create(data):
    #     return Etudiant.objects.create(**data)

    @staticmethod
    @transaction.atomic
    def create(data):
        # 1️⃣ Création User (AUTH)
        user = User.objects.create_user(
            username=data['email'],
            email=data['email'],
            password=data['password'],
            role=User.Role.ETUDIANT
        )

        # 2️⃣ Création Etudiant (METIER)
        etudiant = Etudiant.objects.create(
            user=user,
            nom=data['nom'],
            prenom=data['prenom'],
            telephone=data['telephone']
        )

        return etudiant

    @staticmethod
    def get_all():
        return Etudiant.objects.all()

    @staticmethod
    def get_by_id(etudiant_id):
        return get_object_or_404(Etudiant, id=etudiant_id)

    @staticmethod
    def update(etudiant, data):
        for key, value in data.items():
            setattr(etudiant, key, value)
        etudiant.save()
        return etudiant

    @staticmethod
    def delete(etudiant):
        etudiant.delete()
