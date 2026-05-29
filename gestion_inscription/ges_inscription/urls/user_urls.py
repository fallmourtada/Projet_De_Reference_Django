from django.urls import path
from ges_inscription.views.user_views import AdminAPIView, UserAPIView, UserDetailAPIView

urlpatterns = [
    # Admin
    path('admins/', AdminAPIView.as_view()),
    
    # User simple
    path('users/', UserAPIView.as_view()),
    path('users/<int:id>/', UserDetailAPIView.as_view()),
]
