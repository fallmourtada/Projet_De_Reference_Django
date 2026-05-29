from rest_framework import serializers
from ges_inscription.models.annee_academique import AnneeAcademique
from ges_inscription.models.formation import Formation
# ===================== AnneeAcademique =====================
class AnneeAcademiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnneeAcademique
        fields = '__all__'

class SaveAnneeAcademiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnneeAcademique
        fields = ['libelle', 'active']

class UpdateAnneeAcademiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnneeAcademique
        fields = ['libelle', 'active']