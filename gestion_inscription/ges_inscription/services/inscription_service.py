from django.shortcuts import get_object_or_404
from ges_inscription.models.inscription import Inscription

# ===================== InscriptionService =====================
class InscriptionService:
    @staticmethod
    def create(data):
        return Inscription.objects.create(**data)

    @staticmethod
    def get_all():
        return Inscription.objects.all()

    @staticmethod
    def get_by_id(id):
        return get_object_or_404(Inscription, id=id)

    @staticmethod
    def get_by_etudiant(etudiant_id):
        """Récupérer toutes les inscriptions d'un étudiant"""
        return Inscription.objects.filter(etudiant_id=etudiant_id)

    @staticmethod
    def update(instance, data):
        for key, value in data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    @staticmethod
    def delete(instance):
        instance.delete()