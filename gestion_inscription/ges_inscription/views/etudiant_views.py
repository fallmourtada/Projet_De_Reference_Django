from rest_framework import generics, status
from rest_framework.response import Response

from ges_inscription.models.etudiant import Etudiant
from ges_inscription.serializers.etudiant_serializer import (
    EtudiantSerializer,
    SaveEtudiantSerializer,
    UpdateEtudiantSerializer
)
from ges_inscription.services.etudiant_service import EtudiantService
from rest_framework.permissions import IsAuthenticated


class EtudiantAPIView(generics.GenericAPIView):
    """GET tous, POST"""
    permission_classes = [IsAuthenticated]
    serializer_class = SaveEtudiantSerializer
    queryset = Etudiant.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return SaveEtudiantSerializer
        return EtudiantSerializer

    def get(self, request):
        etudiants = EtudiantService.get_all()
        serializer = EtudiantSerializer(etudiants, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        etudiant = EtudiantService.create(serializer.validated_data)
        return Response(
            {"message": "Etudiant créé avec succès", "id": etudiant.id},
            status=status.HTTP_201_CREATED
        )


class EtudiantDetailAPIView(generics.GenericAPIView):
    """GET by id, PUT, DELETE"""
    permission_classes = [IsAuthenticated]
    queryset = Etudiant.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UpdateEtudiantSerializer
        return EtudiantSerializer

    def get(self, request, id):
        etudiant = EtudiantService.get_by_id(id)
        serializer = EtudiantSerializer(etudiant)
        return Response(serializer.data)

    def put(self, request, id):
        etudiant = EtudiantService.get_by_id(id)
        serializer = self.get_serializer(etudiant, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        etudiant = EtudiantService.update(etudiant, serializer.validated_data)
        return Response(EtudiantSerializer(etudiant).data)

    def delete(self, request, id):
        etudiant = EtudiantService.get_by_id(id)
        EtudiantService.delete(etudiant)
        return Response(status=status.HTTP_204_NO_CONTENT)
