import pandas as pd

# -----------------------------
# Transformation des joueurs
# -----------------------------
def transform_players(df):
    # 1️⃣ Supprimer les doublons sur player_id
    # Problème traité : doublons (problème 1)
    df = df.drop_duplicates(subset="player_id")

    # 4️⃣ Nettoyer les espaces parasites dans le username
    # Problème traité : espaces en début/fin (problème 4)
    df["username"] = df["username"].str.strip()

    # 3️⃣ Convertir les dates d'inscription
    # Problème traité : dates incohérentes (problème 3)
    # Les formats invalides deviennent NaT
    df["registration_date"] = pd.to_datetime(df["registration_date"], errors="coerce")

    # 2️⃣ Vérifier la validité des emails
    # Problème traité : emails invalides (problème 2)
    # Si l'email ne contient pas '@', on met None
    df.loc[~df["email"].str.contains("@", na=False), "email"] = None

    # 6️⃣ Les valeurs manquantes sont conservées comme NaN/None
    # Problème traité : valeurs manquantes (problème 6)
    # MySQL va accepter None pour ces champs

    return df

# -----------------------------
# Transformation des scores
# -----------------------------
def transform_scores(df, valid_player_ids):
    # 1️⃣ Supprimer les doublons sur score_id
    # Problème traité : doublons (problème 1)
    df = df.drop_duplicates(subset="score_id")

    # Conversion des types pour éviter les erreurs
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df["duration_minutes"] = pd.to_numeric(df["duration_minutes"], errors="coerce")
    df["played_at"] = pd.to_datetime(df["played_at"], errors="coerce")

    # 5️⃣ Supprimer les scores négatifs ou nuls
    # Problème traité : scores négatifs (problème 5)
    df = df[df["score"] > 0]

    # 7️⃣ Supprimer les scores dont le player_id n'existe pas dans players
    # Problème traité : références orphelines (problème 7)
    df = df[df["player_id"].isin(valid_player_ids)]

    # 6️⃣ Les valeurs manquantes dans score ou autres colonnes sont converties en None par load.py
    # Problème traité : valeurs manquantes (problème 6)

    return df
