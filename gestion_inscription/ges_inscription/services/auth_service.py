from django.contrib.auth import authenticate, get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class AuthService:

    @staticmethod
    def login(email, password):
        user = authenticate(email=email, password=password)

        if user is None:
            raise Exception("Email ou mot de passe incorrect")

        refresh = RefreshToken.for_user(user)

        return {
            "access_token": str(refresh.access_token),
            "user_id": user.id,
            "email": user.email,
            "role": user.role
        }
