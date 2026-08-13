# FreshRetailNet-50K dataset

## Source

The dataset is obtained from Hugging Face:

`Dingdong-Inc/FreshRetailNet-50K`

It contains two splits, `train` and `eval`, loaded as a Hugging Face
`DatasetDict`. Each split is represented by a `Dataset` object.

## Expected local structure

```text
data/
└── landing/
    └── freshretailnet_50k/
        ├── train.parquet
        └── eval.parquet
```

The files stored under `data/landing/` are excluded from Git.

## Data ingestion

From the project root, run:

```bash
python -m src.data.ingest
```

This command downloads and saves the dataset only when the local Parquet
files are not already available.

## Loading the local dataset

To test the local loading process, run:

```bash
python -c "from src.data.load import load_data; dataset = load_data(); print(dataset)"
```

## Important limitation

The `sale_amount` values were normalized using an unknown coefficient.
Therefore, they must not be interpreted or reported as physical units sold.