import data


def print_member(member):
    """Affiche les informations d'un adhérent (fonction utilitaire)."""
    print(f"Numéro     : {member['member_id']}")
    print(f"Nom        : {member['full_name']}")
    print(f"Sport      : {member['sport']}")
    print(f"Âge        : {member['age']}")
    print(f"Cotisation : {member['membership_fee']}")
    print(f"Statut     : {member['membership_status']}")


def search_member(member_id):  # Rechercher un adhérent
    for member in data.members:
        if member["member_id"] == member_id:
            print_member(member)
            return

    print("Adhérent introuvable.")


def display_highest_fee_member():  # Adhérent(s) ayant la cotisation la plus élevée
    if not data.members:
        print("La liste des adhérents est vide.")
        return

    max_fee = max(m["membership_fee"] for m in data.members)

    print("Adhérent avec la cotisation la plus élevée :")
    for member in data.members:
        if member["membership_fee"] == max_fee:   # gère les égalités
            print("-" * 30)
            print_member(member)


def display_members():  # Afficher tous les adhérents
    if not data.members:
        print("La liste des adhérents est vide.")
        return

    for member in data.members:
        print("-" * 30)
        print_member(member)


def display_top_sport():  # Discipline(s) ayant le plus d'adhérents
    if not data.members:
        print("La liste des adhérents est vide.")
        return

    sport_count = {}
    for member in data.members:
        sport = member["sport"].strip().capitalize()
        sport_count[sport] = sport_count.get(sport, 0) + 1

    highest_count = max(sport_count.values())
    top_sports = [s for s, c in sport_count.items() if c == highest_count]

    print(f"Sport le plus pratiqué : {', '.join(top_sports)} "
          f"({highest_count} adhérent(s))")
