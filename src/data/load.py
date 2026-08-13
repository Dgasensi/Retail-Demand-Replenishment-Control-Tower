from datasets import DatasetDict, load_dataset

from src.data.ingest import EVAL_PATH, TRAIN_PATH

def load_data() -> DatasetDict:
    """Load local FreshRetailNet-50k parquet files"""

    if not TRAIN_PATH.exists() or not EVAL_PATH.exists():
        raise FileNotFoundError(
            "Local dataset files were not found"
            "Run: python -m src.data.ingest"
        )

    dataset = load_dataset(
        "parquet",
        data_files={
            "train": str(TRAIN_PATH),
            "eval": str(EVAL_PATH),
        },
    )

    return dataset