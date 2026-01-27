# Système d'Encodage des Utilisateurs

## Description

Ce programme Python permet d'encoder et de valider les informations des utilisateurs avec des règles de validation strictes adaptées au contexte togolais.

## Fonctionnalités

Le système valide et enregistre les informations suivantes pour chaque utilisateur :

- **Nom et Prénom** : avec validation de format
- **Code Postal** : format togolais (6 chiffres)
- **Email** : format standardisé
- **Login** : identifiant unique
- **Mot de passe** : sécurisé selon les bonnes pratiques

## Règles de Validation

### 1. Nom et Prénom
- Ne doivent pas être identiques
- Contiennent uniquement des lettres et des tirets (-)
- Exemple valide : `Jean-Pierre`

### 2. Code Postal
- Exactement 5 chiffres
- Format togolais standard
- Exemple valide : `01234`

### 3. Email
- Format : `xxxx@xxxx.xxx`
- Doit contenir exactement un symbole `@`
- Doit contenir exactement un point `.` après le `@`
- Exemple valide : `utilisateur@exemple.com`

### 4. Login
- Uniquement des lettres minuscules
- Aucun caractère spécial, chiffre ou majuscule
- Exemple valide : `utilisateur`

### 5. Mot de Passe
- Minimum 10 caractères
- Doit contenir au moins :
  - Une lettre majuscule
  - Une lettre minuscule
  - Un chiffre
  - Un caractère spécial
- Exemple valide : `MonP@ss2024!`

## Utilisation

### Prérequis
- Python 3.x installé sur votre système

### Lancement du programme

```bash
python nom_du_fichier.py
```

### Workflow

1. Le programme démarre et demande les informations du premier utilisateur
2. Chaque champ est validé en temps réel
3. En cas d'erreur, le programme redemande la saisie avec un message explicatif
4. Une fois toutes les informations validées, l'utilisateur est enregistré
5. Le système propose d'ajouter un autre utilisateur
6. Répondre `O` pour continuer ou `N` pour terminer

## Exemple d'Exécution

```
Bienvenue dans le système d'encodage des utilisateurs.

--- Encodage utilisateur 1 ---
Nom : Dupont
Prénom : Marie
Code postal : 12345
Email : marie.dupont@email.tg
Login : mdupont
Mot de passe : Secure@2024!

Utilisateur 1 enregistré :
Nom : Dupont
Prénom : Marie
Code postal : 12345
Email : marie.dupont@email.tg
Login : mdupont
Mot de passe : ************

Voulez-vous ajouter un autre utilisateur ? (O/N) : N

Fin de l'encodage.
```

## Structure du Code

### Fonctions de Validation

- `check_nom_prenom(nom, prenom)` : Valide le nom et le prénom
- `check_cp(cp)` : Valide le code postal togolais
- `check_email(email)` : Valide le format de l'email
- `check_login(login)` : Valide le format du login
- `check_password(pwd)` : Valide la sécurité du mot de passe

### Fonction Principale

- `encoder_utilisateur(numero)` : Gère l'encodage complet d'un utilisateur
- `demarrer_encodage()` : Point d'entrée du programme avec boucle principale

## Sécurité

- Les mots de passe sont affichés masqués (remplacés par des astérisques)
- Validation stricte de tous les champs avant enregistrement
- Utilisation de boucles `while` pour garantir des données valides

## Limitations Actuelles

- Les données ne sont pas sauvegardées dans un fichier ou une base de données
- Pas de limite au nombre d'utilisateurs pouvant être encodés
- Pas de vérification d'unicité du login ou de l'email

## Améliorations Possibles

- Sauvegarde des données dans un fichier CSV ou JSON
- Ajout d'une base de données pour la persistance
- Vérification d'unicité des logins et emails
- Hash des mots de passe pour plus de sécurité
- Interface graphique (GUI)
- Export des données encodées

## Auteur

Développé pour répondre aux besoins d'encodage d'utilisateurs avec validation stricte.

## Licence

Ce code est fourni à des fins éducatives et de démonstration.
