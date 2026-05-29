from .etudiant_urls import urlpatterns as etudiant_urls
from .formation_urls import urlpatterns as formation_urls
from .annee_academique_urls import urlpatterns as annee_academique_urls
from .inscription_urls import urlpatterns as inscription_urls
from .auth_urls import urlpatterns as auth_urls
from .user_urls import urlpatterns as user_urls

urlpatterns = (
    etudiant_urls +
    formation_urls +
    annee_academique_urls +
    inscription_urls +
    auth_urls +
    user_urls
)

