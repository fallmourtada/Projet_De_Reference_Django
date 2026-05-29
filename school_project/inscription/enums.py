# inscription/enums.py
class StatutInscription:
    EN_ATTENTE = "EN_ATTENTE"
    VALIDEE = "VALIDEE"
    REJETEE = "REJETEE"

    CHOICES = [
        (EN_ATTENTE, "En attente"),
        (VALIDEE, "Validée"),
        (REJETEE, "Rejetée"),
    ]
