from django.contrib.auth import get_user_model

User = get_user_model()

class UserService:

    @staticmethod
    def create_user(data, role):
        if User.objects.filter(email=data['email']).exists():
            raise Exception("Utilisateur avec cet email existe déjà")

        user = User.objects.create_user(
            username=data['email'],
            email=data['email'],
            password=data['password'],
            role=role
        )
        return user

    @staticmethod
    def create_admin(data):
        """Créer un utilisateur avec le rôle ADMIN"""
        return UserService.create_user(data, User.Role.ADMIN)

    @staticmethod
    def create_simple_user(data):
        """Créer un utilisateur avec le rôle USER"""
        return UserService.create_user(data, User.Role.USER)

    @staticmethod
    def get_all():
        return User.objects.all()

    @staticmethod
    def get_by_id(user_id):
        from django.shortcuts import get_object_or_404
        return get_object_or_404(User, id=user_id)

    @staticmethod
    def delete(user):
        user.delete()

