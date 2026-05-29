from rest_framework import serializers
from ges_inscription.models.etudiant import Etudiant


class EtudiantSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = Etudiant
        fields = ['id', 'nom', 'prenom', 'telephone', 'email']



class SaveEtudiantSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    nom = serializers.CharField()
    prenom = serializers.CharField()
    telephone = serializers.CharField()


class UpdateEtudiantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'telephone']
