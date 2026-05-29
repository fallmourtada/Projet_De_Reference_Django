from rest_framework import serializers
from ges_inscription.models.inscription import Inscription
from ges_inscription.serializers.etudiant_serializer import EtudiantSerializer
from ges_inscription.serializers.formation_serializer import FormationSerializer
from ges_inscription.serializers.annee_academique_serializer import AnneeAcademiqueSerializer


# ===================== Inscription =====================
class InscriptionSerializer(serializers.ModelSerializer):
    """Serializer pour afficher les détails complets (comme un DTO)"""
    etudiant = EtudiantSerializer(read_only=True)
    formation = FormationSerializer(read_only=True)
    annee_academique = AnneeAcademiqueSerializer(read_only=True)

    class Meta:
        model = Inscription
        fields = ['id', 'date_inscription', 'active', 'etudiant', 'formation', 'annee_academique']


class SaveInscriptionSerializer(serializers.ModelSerializer):
    """Serializer pour créer (on envoie juste les IDs)"""
    class Meta:
        model = Inscription
        fields = ['etudiant', 'formation', 'annee_academique', 'active']


class UpdateInscriptionSerializer(serializers.ModelSerializer):
    """Serializer pour modifier"""
    class Meta:
        model = Inscription
        fields = ['etudiant', 'formation', 'annee_academique', 'active']