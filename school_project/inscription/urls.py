from django.urls import path
from .views import EtudiantAPIView, EtudiantDetailAPIView

urlpatterns = [
    path('etudiants/', EtudiantAPIView.as_view()),
    path('etudiants/<int:id>/', EtudiantDetailAPIView.as_view()),
]
