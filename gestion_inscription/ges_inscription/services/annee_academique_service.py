
from django.shortcuts import get_object_or_404
from ges_inscription.models.annee_academique import AnneeAcademique
# ===================== AnneeAcademiqueService =====================
class AnneeAcademiqueService:
    @staticmethod
    def create(data):
        return AnneeAcademique.objects.create(**data)

    @staticmethod
    def get_all():
        return AnneeAcademique.objects.all()

    @staticmethod
    def get_by_id(id):
        return get_object_or_404(AnneeAcademique, id=id)

    @staticmethod
    def update(instance, data):
        for key, value in data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    @staticmethod
    def delete(instance):
        instance.delete()