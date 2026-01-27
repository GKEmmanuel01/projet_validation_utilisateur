# Fonction de vérification de l'email
def check_email(email):
    if "@" not in email:
        return False

    if "gmail" not in email:
        return False

    if "." not in email:
        return False

    return True
