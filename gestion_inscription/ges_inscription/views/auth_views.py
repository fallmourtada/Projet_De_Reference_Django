from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema

from ges_inscription.serializers.login_serializer import LoginSerializer
from ges_inscription.services.auth_service import AuthService


class LoginAPIView(APIView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    @extend_schema(
        request=LoginSerializer,
        responses={200: dict}
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = AuthService.login(
            serializer.validated_data['email'],
            serializer.validated_data['password']
        )

        return Response(data, status=status.HTTP_200_OK)
