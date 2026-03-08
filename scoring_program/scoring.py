# import json
# from pathlib import Path

# import pandas as pd

# EVAL_SETS = ["test", "private_test"]


# def compute_accuracy(predictions, targets):
#     # Make sure there is no NaN, as pandas ignores them in mean computation
#     predictions = predictions.fillna(-10).values
#     # Return mean of correct predictions
#     return (predictions == targets.values).mean()


# def main(reference_dir, prediction_dir, output_dir):
#     scores = {}
#     for eval_set in EVAL_SETS:
#         print(f'Scoring {eval_set}')

#         predictions = pd.read_csv(
#             prediction_dir / f'{eval_set}_predictions.csv'
#         )
#         targets = pd.read_csv(
#             reference_dir / f'{eval_set}_labels.csv'
#         )

#         scores[eval_set] = float(compute_accuracy(predictions, targets))

#     # Add train and test times in the score
#     json_durations = (prediction_dir / 'metadata.json').read_text()
#     durations = json.loads(json_durations)
#     scores.update(**durations)
#     print(scores)

#     # Write output scores
#     output_dir.mkdir(parents=True, exist_ok=True)
#     (output_dir / 'scores.json').write_text(json.dumps(scores))


# if __name__ == "__main__":
#     import argparse

#     parser = argparse.ArgumentParser(
#         description="Scoring program for codabench"
#     )
#     parser.add_argument(
#         "--reference-dir",
#         type=str,
#         default="/app/input/ref",
#         help="",
#     )
#     parser.add_argument(
#         "--prediction-dir",
#         type=str,
#         default="/app/input/res",
#         help="",
#     )
#     parser.add_argument(
#         "--output-dir",
#         type=str,
#         default="/app/output",
#         help="",
#     )

#     args = parser.parse_args()

#     main(
#         Path(args.reference_dir),
#         Path(args.prediction_dir),
#         Path(args.output_dir)
#     )


import json
from pathlib import Path
import pandas as pd
from sklearn.metrics import f1_score

EVAL_SETS = ["test"]

def compute_f1(predictions, targets):
    # Remplacer les valeurs vides par une chaîne vide
    predictions = predictions.fillna("")
    
    # Extraire la colonne des prédictions et la cible
    y_pred = predictions.iloc[:, -1].values
    y_true = targets['weather_main'].values
    
    # Calculer le Macro F1-Score
    f1 = f1_score(y_true, y_pred, average="macro")
    return f1

def main(reference_dir, prediction_dir, output_dir):
    scores = {}
    for eval_set in EVAL_SETS:
        print(f'Scoring {eval_set}...')

        predictions = pd.read_csv(prediction_dir / f'{eval_set}_predictions.csv')
        targets = pd.read_csv(reference_dir / f'{eval_set}_labels.csv')

        scores[eval_set] = float(compute_f1(predictions, targets))

    # Ajouter les temps d'exécution
    metadata_path = prediction_dir / 'metadata.json'
    if metadata_path.exists():
        json_durations = metadata_path.read_text()
        durations = json.loads(json_durations)
        scores.update(**durations)
        
    print(f"Calculated scores: {scores}")

    # Sauvegarder les scores
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'scores.json').write_text(json.dumps(scores))

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Scoring program for Codabench")
    parser.add_argument("--reference-dir", type=str, default="/app/input/ref")
    parser.add_argument("--prediction-dir", type=str, default="/app/input/res")
    parser.add_argument("--output-dir", type=str, default="/app/output")

    args = parser.parse_args()
    main(Path(args.reference_dir), Path(args.prediction_dir), Path(args.output_dir))