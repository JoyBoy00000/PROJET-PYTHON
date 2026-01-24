# ===============================
# FONCTIONS DE VERIFICATION
# ===============================

# 1) Vérifier Nom / Prénom
def check_nom_prenom(nom, prenom):
    if nom == prenom:
        return False

    i = 0
    while i < len(nom):
        c = nom[i]
        if not (c.isalpha() or c == '-'):
            return False
        i += 1

    i = 0
    while i < len(prenom):
        c = prenom[i]
        if not (c.isalpha() or c == '-'):
            return False
        i += 1

    return True


# 2) Vérifier Code Postal togolais (5 chiffres)
def check_cp(cp):
    if len(cp) != 5:
        return False

    i = 0
    while i < 5:
        if not cp[i].isdigit():
            return False
        i += 1

    return True


# 3) Vérifier email xxxx@xxxx.xxx
def check_email(email):
    if email.count('@') != 1 or email.count('.') != 1:
        return False

    pos_at = email.find('@')
    pos_dot = email.find('.')

    if pos_at < 1 or pos_dot < pos_at + 2:
        return False

    return True


# 4) Vérifier login (minuscules uniquement, sans caractères spéciaux)
def check_login(login):
    i = 0
    while i < len(login):
        c = login[i]
        if not (c.islower() or c.isdigit()):
            return False
        i += 1
    return True


# 5) Vérifier mot de passe sécurisé
def check_password(pwd):
    if len(pwd) < 10:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    i = 0
    while i < len(pwd):
        c = pwd[i]
        if c.isupper():
            has_upper = True
        elif c.islower():
            has_lower = True
        elif c.isdigit():
            has_digit = True
        else:
            has_special = True
        i += 1

    return has_upper and has_lower and has_digit and has_special


# ===============================
# ENCODAGE UTILISATEUR
# ===============================

def encoder_utilisateur(numero):
    print("\n--- Encodage utilisateur", numero, "---")

    nom = input("Nom : ")
    prenom = input("Prénom : ")

    while not check_nom_prenom(nom, prenom):
        print("❌ Nom/Prénom invalide")
        nom = input("Nom : ")
        prenom = input("Prénom : ")

    cp = int(input("Code postal : "))
    while not check_cp(cp):
        print("❌ Code postal invalide")
        cp = int(input("Code postal : "))

    email = input("Email : ")
    while not check_email(email):
        print("❌ Email invalide")
        email = input("Email : ")

    login = input("Login : ")
    while not check_login(login):
        print("❌ Login invalide")
        login = input("Login : ")

    pwd = input("Mot de passe : ")
    while not check_password(pwd):
        print("❌ Mot de passe non sécurisé")
        pwd = input("Mot de passe : ")

    return nom, prenom, cp, email, login, pwd


# ===============================
# PROGRAMME PRINCIPAL
# ===============================

u1 = encoder_utilisateur(1)
u2 = encoder_utilisateur(2)

# Vérification redondance login
while u1[4] == u2[4]:
    print("❌ Login déjà utilisé, veuillez corriger le 2e utilisateur")
    u2 = encoder_utilisateur(2)

# ===============================
# AFFICHAGE FINAL
# ===============================

print("\n===== UTILISATEURS ENREGISTRÉS =====")

print("\nUtilisateur 1")
print("Nom :", u1[0])
print("Prénom :", u1[1])
print("Code postal :", u1[2])
print("Email :", u1[3])
print("Login :", u1[4])
print("Mot de passe :", "*" * len(u1[5]))

print("\nUtilisateur 2")
print("Nom :", u2[0])
print("Prénom :", u2[1])
print("Code postal :", u2[2])
print("Email :", u2[3])
print("Login :", u2[4])
print("Mot de passe :", "*" * len(u2[5]))