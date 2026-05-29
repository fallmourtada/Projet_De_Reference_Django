from rest_framework import generics, status
from rest_framework.response import Response
# ===================== Inscription =====================
from ges_inscription.models.inscription import Inscription
from ges_inscription.serializers.inscription_serializer import InscriptionSerializer, SaveInscriptionSerializer, UpdateInscriptionSerializer
from ges_inscription.services.inscription_service import InscriptionService
from rest_framework.permissions import IsAuthenticated


class InscriptionAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Inscription.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return SaveInscriptionSerializer
        return InscriptionSerializer

    def get(self, request):
        inscriptions = InscriptionService.get_all()
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        inscription = InscriptionService.create(serializer.validated_data)
        return Response(InscriptionSerializer(inscription).data, status=status.HTTP_201_CREATED)


class InscriptionDetailAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Inscription.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UpdateInscriptionSerializer
        return InscriptionSerializer

    def get(self, request, id):
        inscription = InscriptionService.get_by_id(id)
        return Response(InscriptionSerializer(inscription).data)

    def put(self, request, id):
        inscription = InscriptionService.get_by_id(id)
        serializer = self.get_serializer(inscription, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        inscription = InscriptionService.update(inscription, serializer.validated_data)
        return Response(InscriptionSerializer(inscription).data)

    def delete(self, request, id):
        inscription = InscriptionService.get_by_id(id)
        InscriptionService.delete(inscription)
        return Response(status=status.HTTP_204_NO_CONTENT)


class InscriptionsByEtudiantAPIView(generics.GenericAPIView):
    """Endpoint pour récupérer les inscriptions d'un étudiant"""
    permission_classes = [IsAuthenticated]
    serializer_class = InscriptionSerializer

    def get(self, request, etudiant_id):
        inscriptions = InscriptionService.get_by_etudiant(etudiant_id)
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)