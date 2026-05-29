from rest_framework import serializers
from .models import Etudiant


class EtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = '__all__'


class SaveEtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'email', 'telephone']


class UpdateEtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'email', 'telephone']
