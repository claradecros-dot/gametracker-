from database import database_connection
from datetime import datetime

def generate_report():
    with database_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM players")
        nb_players = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM scores")
        nb_scores = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(DISTINCT game) FROM scores")
        nb_games = cursor.fetchone()[0]

        cursor.execute("""
            SELECT p.username, s.game, s.score
            FROM scores s
            JOIN players p ON s.player_id = p.player_id
            ORDER BY s.score DESC
            LIMIT 5
        """)
        top_scores = cursor.fetchall()

        cursor.execute("SELECT game, AVG(score) FROM scores GROUP BY game")
        avg_scores = cursor.fetchall()

        cursor.execute("SELECT country, COUNT(*) FROM players GROUP BY country")
        players_by_country = cursor.fetchall()

        cursor.execute("SELECT platform, COUNT(*) FROM scores GROUP BY platform")
        sessions_by_platform = cursor.fetchall()

    with open("output/rapport.txt", "w", encoding="utf-8") as f:
        f.write("="*50 + "\n")
        f.write("GAMETRACKER - Rapport de synthese\n")
        f.write(f"Généré le : {datetime.now()}\n")
        f.write("="*50 + "\n\n")

        f.write("--- Statistiques générales ---\n")
        f.write(f"Nombre de joueurs : {nb_players}\n")
        f.write(f"Nombre de scores : {nb_scores}\n")
        f.write(f"Nombre de jeux : {nb_games}\n\n")

        f.write("--- Top 5 des meilleurs scores ---\n")
        for i, (username, game, score) in enumerate(top_scores, start=1):
            f.write(f"{i}. {username} | {game} | {score}\n")
        f.write("\n")

        f.write("--- Score moyen par jeu ---\n")
        for game, avg in avg_scores:
            f.write(f"{game} : {round(avg, 2)}\n")
        f.write("\n")

        f.write("--- Joueurs par pays ---\n")
        for country, count in players_by_country:
            f.write(f"{country} : {count}\n")
        f.write("\n")

        f.write("--- Sessions par plateforme ---\n")
        for platform, count in sessions_by_platform:
            f.write(f"{platform} : {count}\n")

    print("Rapport généré dans output/rapport.txt")
