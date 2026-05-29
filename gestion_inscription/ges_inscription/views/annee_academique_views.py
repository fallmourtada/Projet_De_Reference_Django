from rest_framework import generics, status
from rest_framework.response import Response

from ges_inscription.models.etudiant import Etudiant
from ges_inscription.serializers.annee_academique_serializer import AnneeAcademiqueSerializer, SaveAnneeAcademiqueSerializer, UpdateAnneeAcademiqueSerializer
from ges_inscription.serializers.etudiant_serializer import (
    EtudiantSerializer,
    SaveEtudiantSerializer,
    UpdateEtudiantSerializer
)
from ges_inscription.services.annee_academique_service import AnneeAcademiqueService
from ges_inscription.models.annee_academique import AnneeAcademique
from rest_framework.permissions import IsAuthenticated
# ===================== AnneeAcademique =====================
class AnneeAcademiqueAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    queryset = AnneeAcademique.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return SaveAnneeAcademiqueSerializer
        return AnneeAcademiqueSerializer

    def get(self, request):
        annees = AnneeAcademiqueService.get_all()
        serializer = AnneeAcademiqueSerializer(annees, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        annee = AnneeAcademiqueService.create(serializer.validated_data)
        return Response(AnneeAcademiqueSerializer(annee).data, status=status.HTTP_201_CREATED)

class AnneeAcademiqueDetailAPIView(generics.GenericAPIView):
    queryset = AnneeAcademique.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UpdateAnneeAcademiqueSerializer
        return AnneeAcademiqueSerializer

    def get(self, request, id):
        annee = AnneeAcademiqueService.get_by_id(id)
        return Response(AnneeAcademiqueSerializer(annee).data)

    def put(self, request, id):
        annee = AnneeAcademiqueService.get_by_id(id)
        serializer = self.get_serializer(annee, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        annee = AnneeAcademiqueService.update(annee, serializer.validated_data)
        return Response(AnneeAcademiqueSerializer(annee).data)

    def delete(self, request, id):
        annee = AnneeAcademiqueService.get_by_id(id)
        AnneeAcademiqueService.delete(annee)
        return Response(status=status.HTTP_204_NO_CONTENT)
