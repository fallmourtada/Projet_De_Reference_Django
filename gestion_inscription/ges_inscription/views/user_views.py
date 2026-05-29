from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from ges_inscription.serializers.user_serializer import UserSerializer, CreateUserSerializer
from ges_inscription.services.user_service import UserService


# ===================== Admin =====================
class AdminAPIView(generics.GenericAPIView):
    """Endpoint pour créer un Admin"""
    permission_classes = [AllowAny]  # Changez à [IsAuthenticated] en production
    serializer_class = CreateUserSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        admin = UserService.create_admin(serializer.validated_data)
        return Response(
            UserSerializer(admin).data, 
            status=status.HTTP_201_CREATED
        )


# ===================== User Simple =====================
class UserAPIView(generics.GenericAPIView):
    """Endpoint pour créer un User simple"""
    permission_classes = [AllowAny]  # Changez à [IsAuthenticated] en production
    serializer_class = CreateUserSerializer

    def get(self, request):
        """Liste tous les utilisateurs"""
        users = UserService.get_all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = UserService.create_simple_user(serializer.validated_data)
        return Response(
            UserSerializer(user).data, 
            status=status.HTTP_201_CREATED
        )


class UserDetailAPIView(generics.GenericAPIView):
    """Endpoint pour voir/supprimer un User"""
    permission_classes = [IsAuthenticated]
    serializer_class = UserSerializer

    def get(self, request, id):
        user = UserService.get_by_id(id)
        return Response(UserSerializer(user).data)

    def delete(self, request, id):
        user = UserService.get_by_id(id)
        UserService.delete(user)
        return Response(status=status.HTTP_204_NO_CONTENT)
