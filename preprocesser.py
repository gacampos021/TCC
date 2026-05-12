import pandas as pd 
from standardizer import mapColumn
from consts import MAPPING_TRANSFERMARKT, MAPPING_BRFOOTBALL


def ajustar_season(df):
    mask = (df['data'].dt.year == 2021) & (df['data'].dt.month.isin([1, 2, 3]))
    print('jogos adiados: '+str(len(df.loc[mask, 'data'])))
    df.loc[mask, 'data'] = df.loc[mask, 'data'].apply(lambda d: d.replace(year=2020))

    return df


def brFootball():
    df = pd.read_csv('data/BR-Football-Dataset.csv')

    df = df[df['tournament'] == 'Serie A']
    
    df = mapColumn(MAPPING_BRFOOTBALL, df, ['home', 'away'])

    df['data'] = pd.to_datetime(df['date'], format='ISO8601')
    df = df.drop(columns=['date'])
    df = ajustar_season(df)
    df['ano'] = df['data'].dt.year
    df['ref_id'] = df['ano'].astype(str)+df['home']+df['away']

    cols = [
        "home",
        "away",
        "home_goal",
        "away_goal",
        "home_corner",
        "away_corner",
        "home_shots",
        "away_shots",
        "time",
        "ht_result",
        "at_result",
        "data",
        "ano"
    ]

    df_val = df[cols]
    df_val['ref_id'] = df['ref_id'].copy()
    df_val = df_val.drop(columns=['at_result', 'ht_result'])
    df_add = df.drop(columns=cols)

    return (df_add, df_val)

def estats():
    return pd.read_csv('data/campeonato-brasileiro-estatisticas-full.csv')

def brasileirao(save=True): 
    if(not save):
        return pd.read_csv('dataOutput/brasileirao.csv')
    df = pd.read_csv('data/campeonato-brasileiro-full.csv')
    df['data'] = pd.to_datetime(df['data'], dayfirst=True)


    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["ID"])
   

    #print(df)
    df_est = estats()

    for est in ['chutes', 'chutes_no_alvo', 'posse_de_bola', 'passes', 'precisao_passes', 'faltas', 'cartao_amarelo', 'cartao_vermelho', 'impedimentos', 'escanteios']:
       
        # Preencher mandante
        df.loc[df["ID"].isin(df_est["partida_id"]),
            f"{est}_mandante"] = df.apply(
                lambda row: df_est.loc[
                    (df_est["partida_id"] == row["ID"]) & (df_est["clube"] == row["mandante"]),
                    est
                ].values[0],
                axis=1
            )
        
        # Preencher visitante
        df.loc[df["ID"].isin(df_est["partida_id"]),
            f"{est}_visitante"] = df.apply(
                lambda row: df_est.loc[
                    (df_est["partida_id"] == row["ID"]) & (df_est["clube"] == row["visitante"]),
                    est
                ].values[0],
                axis=1
            )
        #print(est)
    
    
    #print(df)
    df = ajustar_season(df)
    df['ano'] = df['data'].dt.year
    df['ref_id'] = df['ano'].astype(str)+df['mandante']+df['visitante']
    
    if(save):
        df.sort_values(by="data").to_csv('dataOutput/brasileirao.csv', index=False)

    return  df.sort_values(by="data")

def cartoes():
    df = pd.read_csv('data/campeonato-brasileiro-cartoes.csv')

    print(df.columns)

def brGols():
    df = pd.read_csv('data/campeonato-brasileiro-gols.csv')

    print(df.columns)

def transfermarkt():
    df = pd.read_csv('data/mundo_transfermarkt.csv')
    df = mapColumn(MAPPING_TRANSFERMARKT, df, ['time_mandante', 'time_visitante'])
    df = df.drop_duplicates()
    df['ref_id'] = df['ano_campeonato'].astype(str)+df['time_mandante']+df['time_visitante']
    colunas = [
        "arbitro",
        "publico",
        "publico_max",
        "colocacao_mandante",
        "colocacao_visitante",
        "valor_equipe_titular_mandante",
        "valor_equipe_titular_visitante",
        "idade_media_titular_mandante",
        "idade_media_titular_visitante",
        "gols_1_tempo_mandante",
        "gols_1_tempo_visitante",
        "chutes_bola_parada_mandante",
        "chutes_bola_parada_visitante",
        "chutes_fora_mandante",
        "chutes_fora_visitante",
        "defesas_mandante",
        "defesas_visitante"
    ]
    
    df_add = df[colunas]
    df_add['ref_id'] = df['ref_id'].copy()

    df = df.drop(columns=colunas)

    return (df_add, df)