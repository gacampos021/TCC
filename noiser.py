import pandas as pd
import numpy as np
from proportionsProblems import findProportionsMissing
import random
import math
from QDIdentifier import duplicated
from consts import KB_TABLE, MAPPING_TEAMS_NOISER, MAPPING_STADIUM_NOISER, MAPPING_COACHES_NOISER
from typing import Iterable


def duplicate_rows(df, fraction):
    n = len(df)
    if n == 0:
        if fraction == 0:
            return df.copy()
        raise ValueError("DataFrame vazio; não é possível atingir fraction > 0 sem linhas originais.")
    if fraction <= 0:
        return df.copy()
    if not (0 < fraction < 1):
        raise ValueError("fraction deve estar entre 0 e 1 (exclusive).")
    k_float = (fraction * n) / (1 - fraction)
    k_floor = math.floor(k_float)
    k_ceil = math.ceil(k_float)
    def frac_for(k):
        return k / (n + k) if (n + k) > 0 else 0
    k = k_floor if abs(frac_for(k_floor) - fraction) <= abs(frac_for(k_ceil) - fraction) else k_ceil
    if k == 0:
        return df.copy()
    samp = df.sample(n=k, replace=(k > n))
    return pd.concat([df, samp], ignore_index=True)

def insert_nan(df, fraction, cols=[], opcoes={}):
    if len(cols) == 0:
        cols = df.columns
    samp = df.sample(frac=fraction, axis=0) # by index
    df=pd.concat([df,samp], axis=0)
    df=df.drop_duplicates(keep=False)
    
    for i in samp.index:
        for j in selectCol(opcoes):
            samp.loc[i,j]=np.nan
    df=pd.concat([df,samp], axis=0)
    return(df)

def selectCol(opcoes):
    escolha = random.choices(
        population=list(opcoes.keys()),
        weights=list(opcoes.values()),
        k=20  # quantidade de itens a sortear
    )
    return escolha

def introduce_typos(df: pd.DataFrame, fraction: float, cols: Iterable[str]) -> pd.DataFrame:
    if not 0 < fraction <= 1:
        raise ValueError("fraction deve estar no intervalo (0, 1].")
    
    df_out = df.copy(deep=True)
    sampled_idx = df_out.sample(frac=fraction, axis=0).index

    for col in cols:
        if col not in df_out.columns:
            continue
        for idx in sampled_idx:
            val = df_out.at[idx, col]
            if pd.isna(val):
                continue
            s = str(val)
            if len(s) < 2:
                continue
            chars = list(s)

            mode = random.choice(["swap", "missclick"])

            if mode == "swap" and len(chars) > 1:
                pos = random.randint(1, len(chars) - 1)
                if chars[pos] != chars[pos - 1]:
                    chars[pos], chars[pos - 1] = chars[pos - 1], chars[pos]

            elif mode == "missclick":
                pos = random.randint(0, len(chars) - 1)
                old_char = chars[pos].lower()
                if old_char in KB_TABLE:
                    new_char = random.choice(KB_TABLE[old_char])
                    if chars[pos].isupper():
                        new_char = new_char.upper()
                    chars[pos] = new_char

            df_out.at[idx, col] = "".join(chars)
    return df_out

def standard_problem(df, fraction, cols):
    sample_indices = df.sample(frac=fraction).index

    # 2. Separa o DataFrame em duas partes: a que será modificada e a que permanecerá intacta
    rows_to_modify = df.loc[sample_indices].copy()
    df_original_kept = df.drop(sample_indices)
    df_choachs  = pd.read_csv('mapping_coachs.csv')
    # Dicionários de mapeamento devem estar definidos no escopo onde esta função é chamada
    # Ex: MAPPING_TEAMS_NOISER, MAPPING_STADIUM_NOISER, MAPPING_COACHES_NOISER

    # 3. Aplica a lógica de ruído apenas nas linhas separadas
    for col in cols:
        sample_indices = rows_to_modify.sample(frac=0.5).index
        rows = rows_to_modify.loc[sample_indices].copy()
        rows_to_modify = rows_to_modify.drop(sample_indices)
        mapping = None
        if col in ("mandante", "visitante"):
            mapping = MAPPING_TEAMS_NOISER
        elif col == "arena":
            mapping = MAPPING_STADIUM_NOISER
        elif col in ("tecnico_mandante", "tecnico_visitante"):
            opt = ['canonical_name', 'abbreviation', 'nickname', 'surname']
            for i in rows.index:
                col_choice = opt[random.randint(0, 3)]
                matching = df_choachs.loc[df_choachs['listed_name'] == rows.loc[i, col], col_choice]
                if not matching.empty:
                    rows.loc[i, col] = matching.iloc[0]  # pega o primeiro valor
                    print( rows.loc[i, col] )
                

        if mapping and col not in ("tecnico_mandante", "tecnico_visitante"):
            def apply_noise(original_value):
                """Aplica a lógica de ruído a um único valor."""
                if original_value in mapping and mapping[original_value]:
                    new_value = random.choice(mapping[original_value])
                    if new_value == original_value:
                        return original_value.lower()
                    else:
                        return new_value
                return original_value

            rows[col] = rows[col].apply(apply_noise)

        rows_to_modify = pd.concat([rows_to_modify, rows])

    # 4. Concatena os dados originais mantidos com os dados da amostra modificada
    df_final = pd.concat([df_original_kept, rows_to_modify])

    return df_final

df = pd.read_csv('final.csv')
df = df.drop(columns=["formacao_mandante", "formacao_visitante"], errors='ignore')  
opcoes = findProportionsMissing()

""" for i in [0.05, 0.1, 0.2, 0.4]:
    duplicate_rows(df, i).to_csv(f'noise/dupli/dupli_{i}.csv', index=False)
    print(f'noise/dupli/dupli_{i}.csv SAVED!') 

for i in [0.05, 0.1, 0.2, 0.4]:
    insert_nan(df,i,opcoes=opcoes).to_csv(f'noise/miss/miss_{i}.csv', index=False)
    print(f'noise/miss/miss_{i}.csv SAVED!')    


for i in [0.05, 0.1, 0.2, 0.4]:
    introduce_typos(df, i, cols).to_csv(f'noise/typo/typo_{i}.csv', index=False)
    print(f'noise/typo/typo_{i}.csv SAVED!') 
    
cols = ['mandante', 'visitante', 'arena', 'tecnico_visitante', 'tecnico_mandante']
for i in [0.05, 0.1, 0.2, 0.4]:
    standard_problem(df, i, cols).to_csv(f'noise/str/str_{i}.csv', index=False)
    print(f'noise/str/str_{i}.csv SAVED!')"""