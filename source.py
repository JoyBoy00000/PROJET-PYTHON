

# Fonctions requises pour les besoins 


# 1)Fonction pour vérifier  Nom / Prénom

def check_nom_prenom(nom, prenom):

 	# Vérifier que nom et prénom ne sont pas identiques

    if nom == prenom:
        return False

	# Vérifier que nom et prénom contiennent uniquement des lettres et des tirets
    # Ce sont des boucles  pour parcourir chaque caractère du nom et du prénom 

    i = 0
    while i < len(nom):
        if not (nom[i].isalpha() or nom[i] == '-'):
            return False
        i += 1
    i = 0
    while i < len(prenom):
        if not (prenom[i].isalpha() or prenom[i] == '-'):
            return False
        i += 1
    return True

# 2)Fonction pour vérifier que le Code Postal togolais contienne 6 caracteres comme cela est le cas au Togo

def check_cp(cp: str):
    """
    Vérifie si cp est au format : deux chiffres, BP , puis deux chiffres (ex: 12BP34).
    """
    if len(cp) != 6:
        return False

    # 2 chiffres
    if not (cp[0].isdigit() and cp[1].isdigit()):
        return False

    # 2 lettres (BP)
    if not (cp[2] == 'B' and cp[3] == 'P'):
        return False

    # 2 chiffres
    if not (cp[4].isdigit() and cp[5].isdigit()):
        return False

    return True


# 3) S'assurer que le format de l'email soit sous la forme xxxx@xxxx.xxx

def check_email(email):
    if email.count('@') != 1:
        return False
    partie_avant, reste = email.split('@')
    if len(partie_avant) < 1:
        return False
    if reste.count('.') != 1:
        return False
    domaine, extension = reste.split('.')
    if len(domaine) < 1 or len(extension) < 1:
        return False
    return True

# 4) Vérifier login (minuscules uniquement, sans caractères spéciaux)

def check_login(login):
    i = 0
    while i < len(login):
        if not login[i].islower():
            return False
        i += 1
    return True

# 5) Vérifier mot de passe sécurisé

def check_password(pwd):
    if len(pwd) < 10:
        return False
    maj = False
    minusc = False
    chiffre = False
    special = False
    i = 0
    while i < len(pwd):
        c = pwd[i]
        if c.isupper():
            maj = True
        elif c.islower():
            minusc = True
        elif c.isdigit():
            chiffre = True
        else:
            special = True
        i += 1
    return maj and minusc and chiffre and special

# Fonction pour encoder un utilisateur

def encoder_utilisateur(numero):
    print(f"\n--- Encodage utilisateur {numero} ---")

    # Nom / Prénom
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    while not check_nom_prenom(nom, prenom):
        print("Nom/Prénom invalide. Ils ne doivent pas être identiques et doivent contenir uniquement lettres et tirets.")
        nom = input("Nom : ")
        prenom = input("Prénom : ")

    # Code postal

    cp = input("Code postal : ")
    while not check_cp(cp):
        print("Code postal invalide. 6 caractères sont requis dont le format : 2 chiffres, BP , 2 chiffres.")
        cp = input("Code postal : ")

    # Email

    email = input("Email : ")
    while not check_email(email):
        print("Email invalide. Format attendu : xxxx@xxxx.xxx")
        email = input("Email : ")

    # Login

    login = input("Login : ")
    while not check_login(login):
        print("Login invalide. Seules les lettres minuscules sont autorisées.")
        login = input("Login : ")

    # Mot de passe

    pwd = input("Mot de passe : ")
    while not check_password(pwd):
        print("Mot de passe non sécurisé. Au moins 10 caractères avec majuscule, minuscule, chiffre et caractère spécial.")
        pwd = input("Mot de passe : ")

    # Affichage immédiat

    print(f"\nUtilisateur {numero} enregistré :")
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Code postal :", cp)
    print("Email :", email)
    print("Login :", login)
    print("Mot de passe :", "*" * len(pwd))

    utilisateurs[numero] = {
        "login": login,
        "password": pwd
    }

#Fonction de Connexion 
def connexion_utilisateur():
    print("\n--- Connexion utilisateur ---")

    numero = int(input("Quel utilisateur veut se connecter (numéro) ? : "))

    if numero not in utilisateurs:
        print("Utilisateur inexistant.")
        return

    if blacklist.get(numero, False):
        print("Utilisateur blacklisté. Connexion refusée.")
        return

    tentatives = 0

    while tentatives < 3:
        login = input("Login : ")
        pwd = input("Mot de passe : ")

        if (login == utilisateurs[numero]["login"] and
            pwd == utilisateurs[numero]["password"]):
            print("Connexion réussie ")
            return
        else:
            tentatives += 1
            print("Identifiants incorrects ")

    blacklist[numero] = True
    print("Trop de tentatives. Utilisateur blacklisté ")


# Programme principal

def demarrer_encodage():
    print("Bienvenue dans le système d'encodage des utilisateurs.")
    numero = 1
    while True:
        encoder_utilisateur(numero)
        numero += 1

        # Repeat until

        reponse = input("\nVoulez-vous ajouter un autre utilisateur ? (O/N) : ").upper()
        while reponse not in ("O", "N"):
            reponse = input("Répondez par O ou N : ").upper()
        if reponse == "N":
            print("\nFin de l'encodage.")

            while True:
                choix = input("Souhaitez-vous vous connecter ? (O/N) : ").upper()
                while choix not in ("O", "N"):
                    choix = input("Répondez par O ou N : ").upper()

                if choix == "N":
                    print("Programme terminé.")
                    return
                else:
                    connexion_utilisateur()

# Stockage des utilisateurs encodés
utilisateurs = {}
blacklist = {}

# Lancer le programme

demarrer_encodage()
