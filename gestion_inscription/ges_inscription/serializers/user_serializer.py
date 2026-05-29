from rest_framework import serializers
from ges_inscription.models.user import User


class UserSerializer(serializers.ModelSerializer):
    """Serializer pour afficher les infos d'un User (sans password)"""
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'role', 'date_joined']


class CreateUserSerializer(serializers.Serializer):
    """Serializer pour créer un User (Admin ou User simple)"""
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=6)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Un utilisateur avec cet email existe déjà")
        return value
