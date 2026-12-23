import data  

AGE_MIN = 5
AGE_MAX = 100


def find_member(member_id):
    """Cherche un adhérent par son identifiant.
    Retourne le dictionnaire trouvé, ou None s'il n'existe pas."""
    for m in data.members:
        if m["member_id"] == member_id:
            return m
    return None


def add_member(member):
    """Inscrit un nouvel adhérent après validation de toutes les données.
    Retourne True si l'ajout réussit, False sinon."""

    # L'identifiant doit être unique
    if find_member(member["member_id"]) is not None:
        print("Erreur : cet identifiant existe déjà.")
        return False

    # Le nom et le sport ne doivent pas être vides
    if member["full_name"].strip() == "" or member["sport"].strip() == "":
        print("Erreur : le nom et le sport sont obligatoires.")
        return False

    # L'âge doit être un entier compris entre AGE_MIN et AGE_MAX
    if type(member["age"]) != int or not (AGE_MIN <= member["age"] <= AGE_MAX):
        print(f"Erreur : âge invalide (entre {AGE_MIN} et {AGE_MAX}).")
        return False

    # La cotisation doit être un nombre positif
    if type(member["membership_fee"]) not in (int, float) or member["membership_fee"] < 0:
        print("Erreur : cotisation invalide.")
        return False

    # Le statut doit appartenir aux valeurs autorisées
    member["membership_status"] = member["membership_status"].strip().lower()
    if member["membership_status"] not in data.STATUS_VALIDES:
        print("Erreur : statut invalide (actif ou suspendu).")
        return False

    member["full_name"] = member["full_name"].strip()
    member["sport"] = member["sport"].strip()

    data.members.append(member)
    print("Adhérent inscrit avec succès.")
    return True


def delete_member(member_id):
    """Supprime un adhérent existant.
    Retourne True si la suppression réussit, False sinon."""
    m = find_member(member_id)

    if m is None:
        print("Erreur : adhérent introuvable.")
        return False

    data.members.remove(m)
    print("Adhérent supprimé avec succès.")
    return True


def update_membership_status(member_id, status):
    """Modifie le statut d'un adhérent (actif ou suspendu).
    Retourne True si la modification réussit, False sinon."""
    m = find_member(member_id)

    if m is None:
        print("Erreur : adhérent introuvable.")
        return False

    status = status.strip().lower()
    if status not in data.STATUS_VALIDES:
        print("Erreur : statut invalide (actif ou suspendu).")
        return False

    m["membership_status"] = status
    print("Statut mis à jour.")
    return True
