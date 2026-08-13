from pathlib import Path
from datasets import load_dataset


DATASET_NAME = "Dingdong-Inc/FreshRetailNet-50K"

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LANDING_DIR = (
    PROJECT_ROOT
    / "data"
    / "landing"
    / "freshretailnet_50k"
)

TRAIN_PATH = LANDING_DIR / "train.parquet"
EVAL_PATH = LANDING_DIR / "eval.parquet"


def ingest_data() -> None:
    """Download FreshRetailNet-50K if it is not already available locally."""

    LANDING_DIR.mkdir(parents=True, exist_ok=True)

    if TRAIN_PATH.exists() and EVAL_PATH.exists():
        print("Dataset already available locally.")
        print(f"Train: {TRAIN_PATH}")
        print(f"Eval:  {EVAL_PATH}")
        return

    print(f"Downloading dataset: {DATASET_NAME}")

    dataset = load_dataset(DATASET_NAME)

    dataset["train"].to_parquet(TRAIN_PATH)
    dataset["eval"].to_parquet(EVAL_PATH)

    print("Dataset saved successfully.")
    print(f"Train: {TRAIN_PATH}")
    print(f"Eval:  {EVAL_PATH}")


if __name__ == "__main__":
    ingest_data()