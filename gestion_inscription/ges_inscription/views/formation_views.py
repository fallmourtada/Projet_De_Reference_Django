from rest_framework import generics, status
from rest_framework.response import Response

from ges_inscription.models.formation import Formation
from ges_inscription.serializers.formation_serializer import FormationSerializer, SaveFormationSerializer, UpdateFormationSerializer
from ges_inscription.services.formation_service import FormationService
from rest_framework.permissions import IsAuthenticated

# ===================== Formation =====================
class FormationAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Formation.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return SaveFormationSerializer
        return FormationSerializer

    def get(self, request):
        formations = FormationService.get_all()
        serializer = FormationSerializer(formations, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        formation = FormationService.create(serializer.validated_data)
        return Response(FormationSerializer(formation).data, status=status.HTTP_201_CREATED)

class FormationDetailAPIView(generics.GenericAPIView):
    queryset = Formation.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UpdateFormationSerializer
        return FormationSerializer

    def get(self, request, id):
        formation = FormationService.get_by_id(id)
        return Response(FormationSerializer(formation).data)

    def put(self, request, id):
        formation = FormationService.get_by_id(id)
        serializer = self.get_serializer(formation, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        formation = FormationService.update(formation, serializer.validated_data)
        return Response(FormationSerializer(formation).data)

    def delete(self, request, id):
        formation = FormationService.get_by_id(id)
        FormationService.delete(formation)
        return Response(status=status.HTTP_204_NO_CONTENT)