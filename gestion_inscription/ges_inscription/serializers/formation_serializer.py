from rest_framework import serializers
from ges_inscription.models.formation import Formation

# ===================== Formation =====================
class FormationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Formation
        fields = '__all__'

class SaveFormationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Formation
        fields = ['nom', 'description']

class UpdateFormationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Formation
        fields = ['nom', 'description'] 