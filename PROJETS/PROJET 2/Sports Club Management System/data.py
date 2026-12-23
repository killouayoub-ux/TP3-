import os

FILE_NAME = "sport.txt"                  
STATUS_VALIDES = ("actif", "suspendu")   
members = []                             


def load_data():
    """Charge les adhérents depuis sport.txt dans la liste members."""
    members.clear()   # Vide la liste (sans la réassigner, pour que les autres modules la voient)

    # Si le fichier n'existe pas, on garde une liste vide
    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = [p.strip() for p in line.split(";")]
            if len(parts) != 6:
                continue

            # member_id et age doivent être des entiers
            if not parts[0].isdigit() or not parts[3].isdigit():
                continue

            # Conversion du prix : on remplace la virgule par un point si besoin
            fee_text = parts[4].replace(",", ".")
            if not fee_text.replace(".", "", 1).isdigit():
                continue   # La cotisation doit être un nombre positif

            # Le statut doit être valide
            status = parts[5].lower()
            if status not in STATUS_VALIDES:
                continue

            member_id = int(parts[0])

            # Ignorer les identifiants en double
            if any(m["member_id"] == member_id for m in members):
                continue

            members.append({
                "member_id": member_id,
                "full_name": parts[1],
                "sport": parts[2],
                "age": int(parts[3]),
                "membership_fee": float(fee_text),
                "membership_status": status,
            })


def save_data():
    """Sauvegarde la liste members dans sport.txt (écrase l'ancien contenu)."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for m in members:
            # Une ligne par adhérent, champs séparés par des points-virgules
            line = (f"{m['member_id']};{m['full_name']};{m['sport']};"
                    f"{m['age']};{m['membership_fee']};{m['membership_status']}\n")
            f.write(line)
