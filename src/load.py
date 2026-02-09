from database import database_connection

def load_players(df):
    with database_connection() as conn:
        cursor = conn.cursor()
        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO players (player_id, username, email, registration_date, country, level)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                username=VALUES(username),
                email=VALUES(email),
                registration_date=VALUES(registration_date),
                country=VALUES(country),
                level=VALUES(level)
            """, tuple(row.fillna(None)))

def load_scores(df):
    with database_connection() as conn:
        cursor = conn.cursor()
        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO scores (score_id, player_id, game, score, duration_minutes, played_at, platform)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                player_id=VALUES(player_id),
                game=VALUES(game),
                score=VALUES(score),
                duration_minutes=VALUES(duration_minutes),
                played_at=VALUES(played_at),
                platform=VALUES(platform)
            """, tuple(row.fillna(None)))

