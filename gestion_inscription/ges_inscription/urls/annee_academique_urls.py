from django.urls import path
from ges_inscription.views.annee_academique_views import AnneeAcademiqueAPIView, AnneeAcademiqueDetailAPIView

urlpatterns = [
    # Annee Academique
    path('annees-academiques/', AnneeAcademiqueAPIView.as_view()),
    path('annees-academiques/<int:id>/', AnneeAcademiqueDetailAPIView.as_view()),
]
