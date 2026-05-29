from django.shortcuts import get_object_or_404
from ges_inscription.models.formation import Formation

# ===================== FormationService =====================
class FormationService:
    @staticmethod
    def create(data):
        return Formation.objects.create(**data)

    @staticmethod
    def get_all():
        return Formation.objects.all()

    @staticmethod
    def get_by_id(id):
        return get_object_or_404(Formation, id=id)

    @staticmethod
    def update(instance, data):
        for key, value in data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    @staticmethod
    def delete(instance):
        instance.delete()