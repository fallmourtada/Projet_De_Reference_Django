from django.urls import path
from ges_inscription.views.etudiant_views import EtudiantAPIView, EtudiantDetailAPIView

urlpatterns = [
    path('etudiants/', EtudiantAPIView.as_view(), name='etudiant-list'),
    path('etudiants/<int:id>/', EtudiantDetailAPIView.as_view(), name='etudiant-detail'),
]
