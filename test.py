from polyfuzz import PolyFuzz
import pandas as pd
from consts import MAPPING_STADIUM_NOISER

df = pd.read_csv('final.csv')

""" print(len(df.columns))

mapping_invertido = {var.strip(): key for key, variations in MAPPING_STADIUM_NOISER.items() for var in variations}

# aplica o mapeamento
df["arena"] = df["arena"].map(mapping_invertido).fillna(df["arena"])


colunas = ["arena", "mandante", 'visitante', 'tecnico_mandante', 'tecnico_visitante']

contagem_unicos = df.loc[:, colunas].nunique()

print(contagem_unicos)

# vê os anos únicos que sua base cobre
anos_cobertos = df["ano"].unique()
anos_cobertos.sort()  # organiza em ordem crescente

print("Anos cobertos pela base:", anos_cobertos)
print(len(df)) """

cols = ['mandante', 'visitante', 'arena', 'tecnico_visitante', 'tecnico_mandante']

df_noised = pd.read_csv('noise/typo/typo_0.4.csv')

teams = df['mandante'].unique().tolist()
arena = df['arena'].unique().tolist()
tecnico_mand = df['tecnico_mandante'].unique().tolist()
tecnico_vis = df['tecnico_visitante'].unique().tolist()

noised_man = df_noised['mandante'].unique().tolist() 
noised_arena= df_noised['arena'].unique().tolist() 
noised_vis= df_noised['visitante'].unique().tolist() 
noised_tecnico_vis = df_noised['tecnico_visitante'].unique().tolist()
noised_tecnico_man = df_noised['tecnico_mandante'].unique().tolist() 

model_mand = PolyFuzz("TF-IDF").match(noised_man , teams)
model_vis = PolyFuzz("TF-IDF").match(noised_vis  , teams)
model_arena = PolyFuzz("TF-IDF").match(noised_arena , arena)
model_tvis = PolyFuzz("TF-IDF").match(noised_tecnico_vis  , tecnico_vis)
model_tmand = PolyFuzz("TF-IDF").match(noised_tecnico_man , tecnico_mand)


matches_mand = model_mand.get_matches()
matches_vis = model_vis.get_matches()
matches_arena = model_arena.get_matches()
matches_tvis = model_tvis.get_matches()
matches_tmand = model_tmand.get_matches()

mapping_dict_mand = matches_mand.set_index('From')['To'].to_dict()
df_noised['mandante'] = df_noised['mandante'].map(mapping_dict_mand)

mapping_dict_vis = matches_vis.set_index('From')['To'].to_dict()
df_noised['visitante'] = df_noised['visitante'].map(mapping_dict_vis)

mapping_dict_arena = matches_arena.set_index('From')['To'].to_dict()
df_noised['arena'] = df_noised['arena'].map(mapping_dict_arena)

mapping_dict_tvis = matches_tvis.set_index('From')['To'].to_dict()
df_noised['tecnico_visitante'] = df_noised['tecnico_visitante'].map(mapping_dict_tvis)

mapping_dict_tmand = matches_tmand.set_index('From')['To'].to_dict()
df_noised['tecnico_mandante'] = df_noised['tecnico_mandante'].map(mapping_dict_tmand)


df_noised.to_csv('dfCorrigidos/typo/typo_correct_0.4.csv', index=False)
