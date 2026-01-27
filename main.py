from checks import check_email

email = input("Entrez votre email : ")

if check_email(email):
    print("Email valide")
else:
    print("Email invalide")
