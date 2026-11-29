import pandas as pd
from .config import FEATURES, TARGET

def load_dataset(path):
    df = pd.read_csv(path)
    missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
    if missing: raise ValueError(f'Dataset is missing required columns: {missing}')
    df = df[FEATURES + [TARGET]].dropna().copy()
    df[TARGET] = df[TARGET].astype(int)
    if not set(df[TARGET].unique()).issubset({0,1}): raise ValueError('machine_failure must contain only 0/1 labels')
    if df.empty: raise ValueError('Dataset has no usable rows')
    return df
