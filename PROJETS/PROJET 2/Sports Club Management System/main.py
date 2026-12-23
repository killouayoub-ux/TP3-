import data
from management import add_member, delete_member, update_membership_status

from display import (
    search_member,
    display_highest_fee_member,
    display_members,
    display_top_sport
)


def display_menu():
    print("\nSPORTS CLUB MANAGEMENT SYSTEM")
    print("1. Inscrire un adhérent")
    print("2. Supprimer un adhérent")
    print("3. Rechercher un adhérent")
    print("4. Afficher la cotisation la plus élevée")
    print("5. Afficher tous les adhérents")
    print("6. Modifier le statut d'adhésion")
    print("7. Afficher le sport le plus pratiqué")
    print("0. Quitter")


def read_int(message):
    """Lit un entier. Retourne None si la saisie est invalide."""
    try:
        return int(input(message))
    except ValueError:
        print("Erreur : veuillez entrer un nombre entier.")
        return None


def read_float(message):
    """Lit un nombre décimal (virgule acceptée). Retourne None si invalide."""
    try:
        return float(input(message).replace(",", "."))
    except ValueError:
        print("Erreur : veuillez entrer un nombre.")
        return None


def main():
    data.load_data()   # Chargement de sport.txt au démarrage

    while True:
        display_menu()
        choice = input("Choisir une option : ").strip()

        if choice == "1":
            member_id = read_int("ID : ")
            if member_id is None:
                continue
            full_name = input("Nom complet : ")
            sport = input("Sport : ")
            age = read_int("Age : ")
            if age is None:
                continue
            fee = read_float("Cotisation : ")
            if fee is None:
                continue
            status = input("Statut (actif/suspendu) : ")

            member = {
                "member_id": member_id,
                "full_name": full_name,
                "sport": sport,
                "age": age,
                "membership_fee": fee,
                "membership_status": status,
            }

            if add_member(member):      # Sauvegarde seulement si l'ajout a réussi
                data.save_data()

        elif choice == "2":
            member_id = read_int("Donner ID à supprimer : ")
            if member_id is not None and delete_member(member_id):
                data.save_data()

        elif choice == "3":
            member_id = read_int("Donner ID à rechercher : ")
            if member_id is not None:
                search_member(member_id)

        elif choice == "4":
            display_highest_fee_member()

        elif choice == "5":
            display_members()

        elif choice == "6":
            member_id = read_int("Donner ID : ")
            if member_id is None:
                continue
            status = input("Nouveau statut (actif/suspendu) : ")
            if update_membership_status(member_id, status):
                data.save_data()

        elif choice == "7":
            display_top_sport()

        elif choice == "0":
            data.save_data()
            print("Merci ! Au revoir.")
            break

        else:
            print("Choix invalide ! Réessayez.")


if __name__ == "__main__":
    main()