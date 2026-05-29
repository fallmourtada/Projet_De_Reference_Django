from django.urls import path
from ges_inscription.views.auth_views import LoginAPIView

urlpatterns = [
    path('auth/login/', LoginAPIView.as_view()),
]
