from .models import Etudiant
from django.shortcuts import get_object_or_404


class EtudiantService:

    @staticmethod
    def create(data):
        return Etudiant.objects.create(**data)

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
