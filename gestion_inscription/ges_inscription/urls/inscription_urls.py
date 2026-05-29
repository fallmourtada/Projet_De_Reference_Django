from django.urls import path
from ges_inscription.views.inscription_views import InscriptionAPIView, InscriptionDetailAPIView, InscriptionsByEtudiantAPIView

urlpatterns = [
    path('inscriptions/', InscriptionAPIView.as_view(), name='inscription-list'),
    path('inscriptions/<int:id>/', InscriptionDetailAPIView.as_view(), name='inscription-detail'),
    path('etudiants/<int:etudiant_id>/inscriptions/', InscriptionsByEtudiantAPIView.as_view(), name='inscriptions-by-etudiant'),
]
