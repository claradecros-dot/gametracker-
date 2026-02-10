from src.extract import extract
from src.transform import transform_players, transform_scores
from src.load import load_players, load_scores
from src.report import generate_report

def main():
    print("Début de l'extraction...")
    # Players
    players_df = extract("data/raw/Players.csv")
    players_clean = transform_players(players_df)
    load_players(players_clean)

    # Scores
    scores_df = extract("data/raw/Scores.csv")
    valid_player_ids = players_clean["player_id"].tolist()
    scores_clean = transform_scores(scores_df, valid_player_ids)
    load_scores(scores_clean)

    # Report
    print("Génération du rapport...")
    generate_report()

if __name__ == "__main__":
    main()