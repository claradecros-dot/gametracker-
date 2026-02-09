import pandas as pd
import os

def extract(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"{filepath} non trouvé")
    df = pd.read_csv(filepath)
    print(f"{len(df)} lignes extraites depuis {filepath}")
    return df
