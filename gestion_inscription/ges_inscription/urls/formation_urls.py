from django.urls import path

from ges_inscription.views.formation_views import FormationAPIView, FormationDetailAPIView


urlpatterns = [
      # Formation
    path('formations/', FormationAPIView.as_view()),
    path('formations/<int:id>/', FormationDetailAPIView.as_view()),
]