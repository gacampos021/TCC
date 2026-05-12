import pandas as pd
from consts import MAPPING_COLUMNS, MAPPING_VALIDATION_TYPES, COLUMNS_TOVALIDATE_ROW,MAPPING_VALIDATION_TYPES2
from QDIdentifier import rowIsValid
import numpy as np

def mapColumn(mapping, df, cols):
    for i in cols:
        df[i] = df[i].map(mapping)

    return df

def columnsName(df):
    return df.rename(columns=MAPPING_COLUMNS)

def columnsType(df):
    mp = MAPPING_VALIDATION_TYPES2
    print('\nfloat')
    for col in mp['float']:
        if col in df.columns:
            print(col)
            df[col] = pd.to_numeric(df[col], errors='coerce')

    print('\nint')
    for col in mp['int']:
        if col in df.columns:
            print(col)
            df[col] = pd.to_numeric(df[col], errors='coerce').astype("Int64")

    print('\ndt')
    for col in mp['dt']:
        if col in df.columns:
            print(col)
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df

def removeFalseCompleteness(df):
    for i in df.index:
        row = df.iloc[i]
        if(not rowIsValid(row)):
            df.loc[i, COLUMNS_TOVALIDATE_ROW] = np.nan
    return df

def convertPerncent(df):
    for i in ['precisao_passes_mandante', 'posse_de_bola_mandante', 'precisao_passes_visitante', 'posse_de_bola_visitante']:
        df[i] = pd.to_numeric(
            df[i].astype(str).str.replace('%', '', regex=False),
            errors='coerce'
        )
        df[i] = df[i]/ 100
    return df