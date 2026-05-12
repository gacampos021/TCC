import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd


df = pd.read_csv('final.csv')
df['data'] = pd.to_datetime(df['data'], errors='coerce')

# corrigir datas de jan a mar de 2020 para 2021
df.loc[
    (df['data'].dt.year == 2020) & (df['data'].dt.month <= 3),
    'data'
] = df.loc[
    (df['data'].dt.year == 2020) & (df['data'].dt.month <= 3),
    'data'
].apply(lambda x: x.replace(year=2021))
df["gols_2_tempo_mandante"] = df["mandante_Placar"] - df["gols_1_tempo_mandante"]
df["gols_2_tempo_visitante"] = df["visitante_Placar"] - df["gols_1_tempo_visitante"]

# saldos mandante
df["saldo_de_gols_1_tempo_mandante"] = df["gols_1_tempo_mandante"] - df["gols_1_tempo_visitante"]
df["saldo_de_gols_2_tempo_mandante"] = df["gols_2_tempo_mandante"] - df["gols_2_tempo_visitante"]
df["saldo_de_gols_partida_mandante"] = df["mandante_Placar"] - df["visitante_Placar"]

# saldos visitante
df["saldo_de_gols_1_tempo_visitante"] = df["gols_1_tempo_visitante"] - df["gols_1_tempo_mandante"]
df["saldo_de_gols_2_tempo_visitante"] = df["gols_2_tempo_visitante"] - df["gols_2_tempo_mandante"]
df["saldo_de_gols_partida_visitante"] = df["visitante_Placar"] - df["mandante_Placar"]
df_gols = pd.read_csv('data/campeonato-brasileiro-gols.csv')
df_gols["minuto"] = pd.to_numeric(df_gols["minuto"], errors='coerce').astype("Int64")
df_card = pd.read_csv('data/campeonato-brasileiro-cartoes.csv')

def goalRating(df):
    df_return = pd.DataFrame(columns=['equipe', 'gols', 'chutes', 'taxa de conversao'])
    for i in df['mandante'].unique():
        gols = df.loc[df['mandante'] == i, 'mandante_Placar'].sum() + df.loc[df['visitante'] == i, 'visitante_Placar'].sum()
        chutes = df.loc[df['mandante'] == i, 'chutes_no_alvo_mandante'].sum() + df.loc[df['visitante'] == i, 'chutes_no_alvo_visitante'].sum()
        df_return.loc[len(df_return)] = [i, gols, chutes, gols/chutes]
    return df_return

def taxaDefesa(df):
    df_return = pd.DataFrame(columns=['equipe', 'gols', 'chutes_ad', 'taxa_chutes_gol'])
    for i in df['mandante'].unique():
        defs = df.loc[df['mandante'] == i, 'defesas_visitante'].sum() + df.loc[df['visitante'] == i, 'defesas_mandante'].sum()
        chutes = df.loc[df['mandante'] == i, 'chutes_no_alvo_visitante'].sum() + df.loc[df['visitante'] == i, 'chutes_no_alvo_mandante'].sum()
        df_return.loc[len(df_return)] = [i, defs, chutes, defs/chutes]
    return df_return


def posseXderrota(df):
    df_return = pd.DataFrame(columns=['equipe', 'qnt_jogos_perdidos', 'total_jogos', 'media_posse'])
    df["resultado"] = np.where(df["mandante_Placar"] > df["visitante_Placar"], df["mandante"], np.where(df["mandante_Placar"] < df["visitante_Placar"], df["visitante"], "-"))

    for i in df['mandante'].unique():
        jogos_mandante = df.loc[(df['mandante'] == i) & (df['posse_de_bola_mandante'] > df['posse_de_bola_visitante'])]
        jogos_visitante = df.loc[(df['visitante'] == i) & (df['posse_de_bola_visitante'] > df['posse_de_bola_mandante'])]

        jogos_maior_posse = pd.concat([jogos_mandante, jogos_visitante])

        qnt_jogos_perdidos = len(jogos_mandante.loc[~jogos_mandante['resultado'].isin([i])]) + \
                             len(jogos_visitante.loc[~jogos_visitante['resultado'].isin([i])])

        qnt_jogos = len(jogos_maior_posse)

        media_posse = pd.concat([
            jogos_mandante['posse_de_bola_mandante'],
            jogos_visitante['posse_de_bola_visitante']
        ]).mean()

        df_return.loc[len(df_return)] = [i, qnt_jogos_perdidos, qnt_jogos, media_posse]

    return df_return



def golsIntervalos(df, df_gols):
    # criar dataframe de retorno
    df_return = pd.DataFrame(columns=[
        'equipe',
        'perc_feitos_0_20',
        'perc_feitos_20_45',
        'perc_feitos_45_75',
        'perc_feitos_75_plus',
        'perc_sofridos_0_20',
        'perc_sofridos_20_45',
        'perc_sofridos_45_75',
        'perc_sofridos_75_plus',
        'gols_total'  
    ])
    
    for equipe in df['mandante'].unique():
        # ids de partidas da equipe
        ids = df.loc[(df['mandante'] == equipe) | (df['visitante'] == equipe), 'ID'].tolist()
        team_gols = df_gols.loc[df_gols['partida_id'].isin(ids)]
        
        # separar feitos e sofridos
        gols_feitos = team_gols.loc[team_gols['clube'] == equipe]
        gols_sofridos = team_gols.loc[team_gols['clube'] != equipe]
        
        # totais
        total_feitos = len(gols_feitos)
        total_sofridos = len(gols_sofridos)
        total_gols = total_feitos + total_sofridos  # soma para a nova coluna
        
        # funções auxiliares
        def pct(gols, start, end=None):
            if end:
                qnt = len(gols.loc[(gols['minuto'] > start) & (gols['minuto'] <= end)])
            else:
                qnt = len(gols.loc[gols['minuto'] > start])
            total = len(gols)
            return (qnt / total * 100) if total > 0 else 0
        
        # feitos
        feitos_0_20 = pct(gols_feitos, 0, 20)
        feitos_20_45 = pct(gols_feitos, 20, 45)
        feitos_45_75 = pct(gols_feitos, 45, 75)
        feitos_75_plus = pct(gols_feitos, 75, None)
        
        # sofridos
        sofridos_0_20 = pct(gols_sofridos, 0, 20)
        sofridos_20_45 = pct(gols_sofridos, 20, 45)
        sofridos_45_75 = pct(gols_sofridos, 45, 75)
        sofridos_75_plus = pct(gols_sofridos, 75, None)
        
        # salvar no dataframe
        df_return.loc[len(df_return)] = [
            equipe,
            feitos_0_20,
            feitos_20_45,
            feitos_45_75,
            feitos_75_plus,
            sofridos_0_20,
            sofridos_20_45,
            sofridos_45_75,
            sofridos_75_plus,
            total_gols  # novo campo
        ]
        
    return df_return

def casaXfora(df, equipe,anos=[2020,2021,2022,2023]):
    jogos_casa = df.loc[df['mandante'] == equipe]
    vitoria_casa = len(jogos_casa.loc[jogos_casa['resultado'] == equipe])
    derrota_casa = len(jogos_casa.loc[(jogos_casa['resultado'] != equipe) & (jogos_casa['resultado'] != '-')])
    empate_casa = len(jogos_casa.loc[jogos_casa['resultado'] == '-'])
    
    # --- Jogos fora ---
    jogos_fora = df.loc[df['visitante'] == equipe]
    vitoria_fora = len(jogos_fora.loc[jogos_fora['resultado'] == equipe])
    derrota_fora = len(jogos_fora.loc[(jogos_fora['resultado'] != equipe) & (jogos_fora['resultado'] != '-')])
    empate_fora = len(jogos_fora.loc[jogos_fora['resultado'] == '-'])
    
    # Cria o DataFrame de retorno com os resultados
    df_return = pd.DataFrame(
        data={
            'equipe': [equipe],
            'vitoriaCasa': [vitoria_casa],
            'vitoriaFora': [vitoria_fora],
            'derrotaCasa': [derrota_casa],
            'derrotaFora': [derrota_fora],
            'empateCasa': [empate_casa],
            'empateFora': [empate_fora]
        }
    )
    
    return df_return

def calc_points(resultado, team_name, opponent_name):

    if pd.isna(resultado):
        return 0
    res = str(resultado).strip()
    if res == '-':
        return 1
    res_low = res.lower()
    if team_name and team_name.lower() in res_low:
        return 3
    if opponent_name and opponent_name.lower() in res_low:
        return 0
    return 0

def aproveitamento(df):
    df_return = pd.DataFrame(columns=['equipe', 'pontos conquistados','aproveitamento casa','aproveitamento fora', 'pontos conquistados casa','pontos conquistados fora', 'pontos diputados casa', 'pontos disputados fora', 'gols tomados', 'media idade'])
    for i in df['mandante'].unique():
        df_filter = df.loc[df['mandante'].isin([i]) | df['visitante'].isin([i])]
        df_cxf = casaXfora(df_filter, i)
        ponto_disputados_casa = (df_cxf["vitoriaCasa"].sum() + df_cxf["derrotaCasa"].sum() + df_cxf["empateCasa"].sum())*3
        ponto_disputados_fora = (df_cxf["vitoriaFora"].sum() + df_cxf["derrotaFora"].sum() + df_cxf["empateFora"].sum())*3
        pontos_conquistados_casa = (df_cxf["vitoriaCasa"].sum()*3) + df_cxf["empateCasa"].sum()
        pontos_conquistados_fora = (df_cxf["vitoriaFora"].sum()*3) + df_cxf["empateFora"].sum()
        aproveitamento_casa = pontos_conquistados_casa/ponto_disputados_casa
        aproveitamento_fora = pontos_conquistados_fora/ponto_disputados_casa
        pontos_conquistados = pontos_conquistados_casa + pontos_conquistados_fora
        df_filter['idade_media_titular_mandante'] = df_filter['idade_media_titular_mandante'].astype(float)
        df_filter['idade_media_titular_visitante'] = df_filter['idade_media_titular_visitante'].astype(float)

        gols_tomados =  df_filter.loc[df_filter['mandante'] == i, 'visitante_Placar'].sum() + df_filter.loc[df_filter['visitante'] == i, 'mandante_Placar'].sum()
        media_idade =  float(df_filter.loc[df_filter['mandante'] == i, 'idade_media_titular_mandante'].mean() + df_filter.loc[df_filter['visitante'] == i, 'idade_media_titular_visitante'].mean())/2
        
        df_return.loc[len(df_return)] = [i, pontos_conquistados, aproveitamento_casa, aproveitamento_fora, pontos_conquistados_casa, pontos_conquistados_fora, ponto_disputados_casa, ponto_disputados_fora, gols_tomados, media_idade]
    return df_return.sort_values('pontos conquistados', ascending=False)

def referencia(df):
    df_golRating = goalRating(df)
    df_defesa = taxaDefesa(df)
    df_aproveitamento = aproveitamento(df)
    df_merged = pd.merge(df_golRating, df_defesa, on="equipe", how="outer")
    df_return = pd.merge(df_merged, df_aproveitamento, on="equipe", how="outer")
    return df_return


def extrair_dados_por_equipe(df):
    sufixos = {
        'chutes': ('chutes_no_alvo_mandante', 'chutes_no_alvo_visitante'),
        'posse': ('posse_de_bola_mandante', 'posse_de_bola_visitante')
    }
    teams = df['mandante'].unique()
    partes = []
    for team in teams:
        df_time = df[(df['mandante'] == team) | (df['visitante'] == team)].copy()
        df_time['home_away'] = np.where(df_time['mandante'] == team, 'H', 'A')
        df_time['Chutes'] = np.where(df_time['home_away'] == 'H',
                                     df_time[sufixos['chutes'][0]],
                                     df_time[sufixos['chutes'][1]])
        df_time['Posse'] = np.where(df_time['home_away'] == 'H',
                                    df_time[sufixos['posse'][0]],
                                    df_time[sufixos['posse'][1]])
        df_time['Color'] = np.where(df_time['resultado'] == team, 'green',
                           np.where(df_time['resultado'] == '-', 'yellow', 'red'))
        df_tmp = pd.DataFrame({
            'equipe': [team] * len(df_time),
            'data': df_time['data'].values,
            'chutes': df_time['Chutes'].values,
            'posse': df_time['Posse'].values,
            'color': df_time['Color'].values
        })
        partes.append(df_tmp)
    if partes:
        df_return = pd.concat(partes, ignore_index=True)
    else:
        df_return = pd.DataFrame(columns=['equipe', 'data', 'chutes', 'posse', 'color'])
    return df_return





st.set_page_config(page_title="Dashboard de Análise de Dados", layout="wide")

# --- Sidebar: filtros ---
# --- Sidebar: filtros ---
st.sidebar.header("Filtros")

# filtro de time
index_padrao = list(df['mandante'].unique()).index('Palmeiras')
time = st.sidebar.selectbox("Selecione um time:", df['mandante'].unique(), index=index_padrao)
equipes = st.sidebar.multiselect(
    "Selecione as equipes para comparação:",
    options=df['mandante'].unique(),
    default=df['mandante'].unique()
    )
equipes.append(time)
# converter datas
df['data'] = pd.to_datetime(df['data'], errors='coerce')

# resultado
df["resultado"] = np.where(
    df["mandante_Placar"] > df["visitante_Placar"],
    df["mandante"],
    np.where(df["mandante_Placar"] < df["visitante_Placar"], df["visitante"], "-")
)
# --- filtro principal: ano ---
anos_disponiveis = sorted(df['data'].dt.year.unique())
anos_selecionados = st.sidebar.multiselect(
    "Selecione o(s) ano(s):",
    options=anos_disponiveis,
    default=[anos_disponiveis[-1]],  # último ano por padrão
    key="year_filter"
)

# limitar datas ao(s) ano(s) selecionado(s)
if anos_selecionados:
    min_date = df.loc[df['data'].dt.year.isin(anos_selecionados), 'data'].min().date()
    max_date = df.loc[df['data'].dt.year.isin(anos_selecionados), 'data'].max().date()
else:
    min_date = df['data'].min().date()
    max_date = df['data'].max().date()

# --- filtro secundário: intervalo de datas ---
start_date, end_date = st.sidebar.slider(
    "Selecione o intervalo dentro do(s) ano(s) escolhido(s):",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date),
    format="DD/MM/YYYY",
    key="date_filter"
)

# --- aplicação dos filtros ---
mask = (
    (df['data'].dt.year.isin(anos_selecionados)) &
    (df['data'].dt.date >= start_date) &
    (df['data'].dt.date <= end_date) &
    ((df['mandante'] == time) | (df['visitante'] == time))
)
mask_date = ((df['data'].dt.year.isin(anos_selecionados)) &
    (df['data'].dt.date >= start_date) &
    (df['data'].dt.date <= end_date))
posse_min, posse_max = st.sidebar.slider(
    "Filtrar por posse de bola (%)",
    min_value=0,
    max_value=100,
    value=(0, 100),
    step=1,
    key="posse_filter"
)

# cria máscara de posse de bola considerando mandante e visitante
mask_posse = (
    ((df['mandante'] == time) & (df['posse_de_bola_mandante'] >= posse_min) & (df['posse_de_bola_mandante'] <= posse_max)) |
    ((df['visitante'] == time) & (df['posse_de_bola_visitante'] >= posse_min) & (df['posse_de_bola_visitante'] <= posse_max))
)

# --- aplicação dos filtros (incluindo posse) ---
mask = (
    (df['data'].dt.year.isin(anos_selecionados)) &
    (df['data'].dt.date >= start_date) &
    (df['data'].dt.date <= end_date) &
    ((df['mandante'] == time) | (df['visitante'] == time)) &
    mask_posse
)

df_filter = df[mask].copy()
df_ref = referencia(df[mask_date])
df_ref = df_ref.loc[df_ref['equipe'].isin(equipes)]
# --- Título ---


# ========================================================
# 1ª LINHA -> CARDS
# ========================================================
l="""
    cartoes_vermelhos = df_filter.loc[(df_filter['mandante'] == time), 'cartao_vermelho_mandante'].sum() + \
                        df_filter.loc[(df_filter['visitante'] == time), 'cartao_vermelho_visitante'].sum()

    jogos_time = len(df_filter[(df_filter['mandante'] == time) | (df_filter['visitante'] == time)])
    media_cartao_vermelho = cartoes_vermelhos / jogos_time if jogos_time else 0

    # cartões amarelos
    cartoes_amarelos = df_filter.loc[(df_filter['mandante'] == time), 'cartao_amarelo_mandante'].sum() + \
                    df_filter.loc[(df_filter['visitante'] == time), 'cartao_amarelo_visitante'].sum()
    media_cartao_amarelo = cartoes_amarelos / jogos_time if jogos_time else 0

    # faltas (media por jogo)
    faltas = df_filter.loc[(df_filter['mandante'] == time), 'faltas_mandante'].sum() + \
            df_filter.loc[(df_filter['visitante'] == time), 'faltas_visitante'].sum()
    media_faltas = faltas / jogos_time if jogos_time else 0

    # faltas sofridas (delta)
    faltas_sofridas = df_filter.loc[(df_filter['mandante'] == time), 'faltas_visitante'].sum() + \
                    df_filter.loc[(df_filter['visitante'] == time), 'faltas_mandante'].sum()
    media_faltas_sofridas = faltas_sofridas / jogos_time if jogos_time else 0

    # impedimentos (media)
    impedimentos = df_filter.loc[(df_filter['mandante'] == time), 'impedimentos_mandante'].sum() + \
                    df_filter.loc[(df_filter['visitante'] == time), 'impedimentos_visitante'].sum()
"""
#df_filter_posse = posseXderrota(df)
#value_posse = df_posse.loc[df_posse['equipe'].isin([time]), ['qnt_jogos_perdidos', 'total_jogos', 'media_posse']]
with st.container():
    col1, col2, col3, col4, col5, col6, col7, col8, col9, col10 = st.columns(10)
    with col1: 
        st.title(time)
    with col2:
        st.metric(label="Quantida de jogos", value=int(len(df_filter)))
    with col3:
        st.metric(label="Vitórias", value=len(df_filter.loc[df_filter['resultado'].isin([time])]))
    with col4:
        st.metric(label="Derrotas", value=len(df_filter.loc[~df_filter['resultado'].isin([time, '-'])]))
    with col5:
        gols_mandante = df_filter.loc[df_filter['mandante'] == time, 'mandante_Placar'].sum()
        gols_visitante = df_filter.loc[df_filter['visitante'] == time, 'visitante_Placar'].sum()
        gols_1_tempo_mandante = df_filter.loc[df_filter['mandante'] == time, 'gols_1_tempo_mandante'].sum()
        gols_1_tempo_visitante = df_filter.loc[df_filter['visitante'] == time, 'gols_1_tempo_visitante'].sum()
        total_gols = gols_mandante + gols_visitante
        total_1_tempo_gols = gols_1_tempo_mandante + gols_1_tempo_visitante
        
        # delta como "submétrica"
        st.metric(label="Gols", value=total_gols, delta=f"ref: {df_ref.loc[~df_ref['equipe'].isin([time]), 'gols_x'].mean()}")
    with col6:
        total_gols_tomados=df_filter.loc[~df_filter['mandante'].isin([time]), 'mandante_Placar'].sum()+df_filter.loc[~df_filter['visitante'].isin([time]), 'visitante_Placar'].sum()
        total_1_tempo_gols_tomados=df_filter.loc[~df_filter['mandante'].isin([time]), 'gols_1_tempo_mandante'].sum()+df_filter.loc[~df_filter['visitante'].isin([time]), 'gols_1_tempo_visitante'].sum()

        st.metric(label='Gols tomados', value= total_gols_tomados, delta=f"ref: {df_ref.loc[~df_ref['equipe'].isin([time]), 'gols tomados'].mean()}")
    with col7:
        df_filter['idade_media_titular_mandante'] = pd.to_numeric(
        df_filter['idade_media_titular_mandante'], errors='coerce'
    )
        st.metric(label='Idade média dos jogadores', value=  f"{df_filter.loc[df_filter['mandante'].isin([time]), 'idade_media_titular_mandante'].mean():.2f}", delta=f"ref: {df_ref.loc[~df_ref['equipe'].isin([time]), 'media idade'].mean()}")
    with col8:
        st.metric(label='Valor médio da equipe', value=  f"R$ {df_filter.loc[df_filter['mandante'].isin([time]), 'valor_equipe_titular_mandante'].mean()/1000000:.2f} Mi")

    # exibir nos cols
    with col9:
        valor = df_ref.loc[df_ref['equipe'] == time, 'taxa de conversao'].values[0] * 100
        media_ref = df_ref.loc[~df_ref['equipe'].isin([time]), 'taxa de conversao'].mean() * 100

        st.metric(
            label="Conversão chutes em gols",
            value=f"{valor:.1f}%",
            delta=f"ref: {media_ref:.1f}%"
        )
    with col10:
        valor = df_ref.loc[df_ref['equipe'] == time, 'taxa_chutes_gol'].mean() * 100
        media_ref = df_ref.loc[~df_ref['equipe'].isin([time]), 'taxa_chutes_gol'].mean() * 100

        st.metric(
            label="Defesas por chutes no gol",
            value=f"{valor:.1f}%",
            delta=f"ref: {media_ref:.1f}%"
        )

# ========================================================
# 2ª LINHA 
# ========================================================

df_aproveitamento = aproveitamento(
    df[(df['data'].dt.date >= start_date) & (df['data'].dt.date <= end_date)]
)
df_cxf = casaXfora(df_filter, time)


total_casa = (
    df_cxf["vitoriaCasa"].sum()
    + df_cxf["empateCasa"].sum()
    + df_cxf["derrotaCasa"].sum()
)
total_fora = (
    df_cxf["vitoriaFora"].sum()
    + df_cxf["empateFora"].sum()
    + df_cxf["derrotaFora"].sum()
)
aprov_casa = df_aproveitamento.loc[df_aproveitamento['equipe'].isin([time]), 'aproveitamento casa'].values[0]
aprov_fora = df_aproveitamento.loc[df_aproveitamento['equipe'].isin([time]), 'aproveitamento fora'].values[0]

# monta dataframe com percentuais + aproveitamento
data = {
    "Resultado": ["Vitória", "Empate", "Derrota"] * 2 + ["Aproveitamento", "Aproveitamento"],
    "Local": ["Casa"]*3 + ["Fora"]*3 + ["Casa", "Fora"],
    "Percentual": [
        df_cxf["vitoriaCasa"].sum() / total_casa * 100,
        df_cxf["empateCasa"].sum() / total_casa * 100,
        df_cxf["derrotaCasa"].sum() / total_casa * 100,
        df_cxf["vitoriaFora"].sum() / total_fora * 100,
        df_cxf["empateFora"].sum() / total_fora * 100,
        df_cxf["derrotaFora"].sum() / total_fora * 100,
        aprov_casa*100,
        aprov_fora*100
    ]
}
df_bar = pd.DataFrame(data)

# gráfico de barras agrupadas (percentuais)
fig_resultado = px.bar(
    df_bar,
    x="Resultado",
    y="Percentual",
    color="Local",
    barmode="group",
    text="Percentual",
    color_discrete_map={
        "Casa": "#1f77b4",   # azul
        "Fora": "#e2710e"    # laranja
    }
)

fig_resultado.update_traces(
    texttemplate="%{text:.1f}%", 
    textposition='outside',
    textfont=dict(size=14, color='black'),
    
)
fig_resultado.update_layout(
    font=dict(color='black', size=14),
    legend_title=dict(text="Local", font=dict(size=14, color='black')),
    legend=dict(font=dict(size=13, color='black')),
    xaxis_title=dict(text="Resultado", font=dict(size=16, color='black')),
    yaxis_title=dict(text="Percentual", font=dict(size=16, color='black')),
    bargap=0.25,
    xaxis=dict(       showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        tickcolor='black',
        tickfont=dict(size=14, color='black'),
    ),
    yaxis=dict(
        ticksuffix="%",
        showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        range=[0,110],
        tickcolor='black',
        tickfont=dict(size=14, color='black'),
    )
)


#################################################################################################
df_time = golsIntervalos(df_filter, df_gols)
# =======
# converte valores 0..1 para 0..100 se necessário
numeric_cols = [c for c in df_time.columns if c != 'equipe']
if len(numeric_cols) > 0 and df_time[numeric_cols].to_numpy().max() <= 1.0:
    df_time[numeric_cols] = df_time[numeric_cols] * 100

# filtra apenas a equipe selecionada
df_team = df_time[df_time['equipe'] == time].copy()
if df_team.empty:
    st.warning(f"Equipe '{time}' não encontrada em df_time.")
    st.stop()

# order dos intervalos de cima para baixo (como na imagem)
intervals = [
    ("75-90", "perc_{}_75_plus"),
    ("45-75", "perc_{}_45_75"),
    ("20-45", "perc_{}_20_45"),
    ("0-20",  "perc_{}_0_20"),
]

# extrai valores em ordem para o time único
y_labels = [lab for lab, _ in intervals]
feitos_vals = []
sofridos_vals = []
for _, pattern in intervals:
    feitos_col = pattern.format('feitos')
    sofridos_col = pattern.format('sofridos')
    # se coluna não existir, usa 0
    feitos_vals.append(float(df_team[feitos_col].iloc[0]) if feitos_col in df_team.columns else 0.0)
    sofridos_vals.append(float(df_team[sofridos_col].iloc[0]) if sofridos_col in df_team.columns else 0.0)

# Cria figura horizontal agrupada
df_team_total_gols = df_filter.loc[(df_filter['mandante'] == time) | (df_filter['visitante'] == time), 'ID'].tolist()
team_gols = df_gols.loc[df_gols['partida_id'].isin(df_team_total_gols)]
gols_feitos_total = len(team_gols.loc[team_gols['clube'] == time])
gols_sofridos_total = len(team_gols.loc[team_gols['clube'] != time])

# extrai valores em ordem para o time único
feitos_vals = []
feitos_gols = []  # quantidade absoluta de gols por intervalo
sofridos_vals = []
sofridos_gols = []

for _, pattern in intervals:
    feitos_col = pattern.format('feitos')
    sofridos_col = pattern.format('sofridos')

    # percentual
    perc_feitos = float(df_team[feitos_col].iloc[0]) if feitos_col in df_team.columns else 0.0
    perc_sofridos = float(df_team[sofridos_col].iloc[0]) if sofridos_col in df_team.columns else 0.0
    feitos_vals.append(perc_feitos)
    sofridos_vals.append(perc_sofridos)

    # número absoluto de gols
    feitos_gols.append(round(gols_feitos_total * perc_feitos / 100))
    sofridos_gols.append(round(gols_sofridos_total * perc_sofridos / 100))
# Cria figura horizontal agrupada
import plotly.graph_objects as go

# --- traces (igual ao seu, com textfont definido) ---
fig_gols = go.Figure()

fig_gols.add_trace(
    go.Bar(
        x=feitos_vals,
        y=y_labels,
        name="Gols marcados",
        orientation='h',
        offsetgroup=1,
        marker=dict(color='rgb(140, 200, 140)'),
        text=[f"{v:.0f}%" for v in feitos_vals],
        textposition='outside',
        textfont=dict(size=14, color='black'),
        hovertemplate="%{y}<br>Gols marcados: %{customdata} (%{x:.1f}%)<extra></extra>",
        customdata=feitos_gols
    )
)

fig_gols.add_trace(
    go.Bar(
        x=sofridos_vals,
        y=y_labels,
        name="Gols sofridos",
        orientation='h',
        offsetgroup=2,
        marker=dict(color='rgb(170, 90, 80)'),
        text=[f"{v:.0f}%" for v in sofridos_vals],
        textposition='outside',
        textfont=dict(size=14, color='black'),
        hovertemplate="%{y}<br>Gols sofridos: %{customdata} (%{x:.1f}%)<extra></extra>",
        customdata=sofridos_gols
    )
)

# --- layout (compatível) ---
fig_gols.update_layout(
    barmode='group',
    plot_bgcolor='white',
    font=dict(size=14, color='black'),  # define fonte padrão (títulos, legendas, etc.)
    xaxis=dict(
        title=dict(text='% (percentual de gols)', font=dict(size=16, color='black')),
        tickfont=dict(size=14, color='black'),
        showgrid=True,
        gridcolor='lightgray',
        gridwidth=1,
        dtick=10,
        zeroline=False,
        range=[0, 40],
        showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        tickcolor='black'
    ),
    yaxis=dict(
        title=dict(text='Minutos', font=dict(size=16, color='black')),
        tickfont=dict(size=14, color='black'),
        showgrid=False,
        showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        tickcolor='black'
    ),
    legend=dict(
        font=dict(size=13, color='black'),
        yanchor='bottom',
        xanchor='right',
        x=1,
        y=1.15
    ),
    margin=dict(l=80, r=60, t=60, b=40),
    width=700,   # aumentei para evitar cortes dos textos "outside"
    height=400
)


# Exibir no

df_time = extrair_dados_por_equipe(df[mask_date])
df_time = df_time.loc[df_time['equipe'].isin(equipes)]
df_plot = df_time[df_time['equipe'] == time].copy()
df_plot['data'] = pd.to_datetime(df_plot['data'])
df_plot = df_plot.sort_values('data')
media_outros = df_time[df_time['equipe'] != time]['chutes'].mean()
media_posse = df_time[df_time['equipe'] != time]['posse'].mean()

fig_chutes = go.Figure()
fig_chutes.add_trace(go.Scatter(
    x=df_plot['data'],
    y=df_plot['chutes'],
    mode='lines+markers',
    name=f'Chutes - {time}',
    marker=dict(
        color=df_plot['color'],
        size=10,
        line=dict(width=1, color='black')
    ),
    line=dict(color='blue')
))
fig_chutes.add_hline(
    y=media_outros,
    line_dash="dash",
    line_color="red",
    annotation_text="Média referencial",
    annotation_position="top right"
)
fig_chutes.update_yaxes(range=[0, 20])


fig_posse = go.Figure()
fig_posse.add_trace(go.Scatter(
    x=df_plot['data'],
    y=df_plot['posse'],
    mode='lines+markers',
    name=f'posse - {time}',
    marker=dict(
        color=df_plot['color'],
        size=10,
        line=dict(width=1, color='black')
    ),
    line=dict(color='blue')
))
fig_posse.add_hline(
    y=media_posse,
    line_dash="dash",
    line_color="red",
    annotation_text="Média referencial",
    annotation_position="top right"
)


fig_posse.update_yaxes(range=[0, 1])




# Filtra todas as partidas em que o time participou (casa ou fora)
df_time = df_filter[
    (df_filter['mandante'] == time) | (df_filter['visitante'] == time)
].copy()

# garante datetime e ordena
df_time['data'] = pd.to_datetime(df_time['data'])
df_time = df_time.sort_values('data').reset_index(drop=True)

# define se jogou em casa ou fora, o adversário e o técnico do time naquela linha
def home_away_row(row, team):
    if row['mandante'] == team:
        return 'H'
    elif row['visitante'] == team:
        return 'A'
    else:
        return None

df_time['home_away'] = df_time.apply(lambda r: home_away_row(r, time), axis=1)
df_time['opponent'] = df_time.apply(
    lambda r: r['visitante'] if r['home_away'] == 'H' else (r['mandante'] if r['home_away'] == 'A' else None),
    axis=1
)
# técnico do time (se jogou em casa pega tecnico_mandante, se fora pega tecnico_visitante)
df_time['tecnico_time'] = df_time.apply(
    lambda r: r['tecnico_mandante'] if r['home_away'] == 'H' else (r['tecnico_visitante'] if r['home_away'] == 'A' else None),
    axis=1
)

# calcula pontos por partida
df_time['points'] = df_time.apply(
    lambda r: calc_points(r['resultado'], time, r['opponent']),
    axis=1
)

# pontos cumulativos
df_time['cum_points'] = df_time['points'].cumsum()

# --- Gráfico: única linha de pontos cumulativos (soma casa + fora) ---
fig = go.Figure()

if 'rodada' not in df_time.columns:
    df_time = df_time.reset_index(drop=True)
    df_time['rodada'] = (df_time.index + 1).astype(int)

# --- trace com 'rodada' incluída no customdata ---
fig.add_trace(go.Scatter(
    x=df_time['rodada'],
    y=df_time['cum_points'],
    mode='lines+markers',
    name=f'Pontos acumulados - {time}',
    marker=dict(
        color=np.where(
            df_time['points'] == 3, 'green',
            np.where(df_time['points'] == 1, 'yellow', 'red')
        ),
        size=10,
        line=dict(width=1, color='black')
    )
))



fig.update_layout(
    xaxis_title="Data",
    yaxis_title="Pontos acumulados",
    hovermode="x unified",
    xaxis=dict(
        title=dict(text='% (percentual de gols)', font=dict(size=16, color='black')),
        tickfont=dict(size=14, color='black'),
        showgrid=True,
        gridcolor='lightgray',
        gridwidth=1,
        dtick=10,
        zeroline=False,
        range=[0, 40],
        showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        tickcolor='black'
    ),
    yaxis=dict(
        title=dict(text='Minutos', font=dict(size=16, color='black')),
        tickfont=dict(size=14, color='black'),
        showgrid=False,
        showline=True,           # mostra a linha do eixo X
        linecolor='black',       # cor preta
        linewidth=2,             # espessura
        mirror=False, 
        ticks='outside',
        tickcolor='black'
    ),
    legend=dict(
        font=dict(size=13, color='black'),
        yanchor='bottom',
        xanchor='right',
        x=1,
        y=1.15
    ),
)





from collections import defaultdict
wins = defaultdict(int)
losses = defaultdict(int)
matches = defaultdict(int)
df_period = df_filter
for _, r in df_period.iterrows():
    em = r['mandante_Estado']
    ev = r['visitante_Estado']

    # contabiliza que cada partida envolve ambos os estados
    if pd.notna(em):
        matches[em] += 1
    if pd.notna(ev):
        matches[ev] += 1

    # resultado por placar (ignora empates)
    a = r['mandante_Placar']
    b = r['visitante_Placar']
    # proteções para valores nulos
    try:
        if pd.notna(a) and pd.notna(b):
            if a > b:
                if pd.notna(em): wins[em] += 1
                if pd.notna(ev): losses[ev] += 1
            elif a < b:
                if pd.notna(ev): wins[ev] += 1
                if pd.notna(em): losses[em] += 1
            else:
                # empate: não conta
                pass
    except Exception:
        pass

estados = sorted(set(list(matches.keys()) + list(wins.keys()) + list(losses.keys())))
stats = []
for s in estados:
    w = wins.get(s, 0)
    l = losses.get(s, 0)
    tot = w + l
    win_rate = (w / tot) if tot > 0 else None
    stats.append({"sigla": s, "wins": int(w), "losses": int(l), "matches_counted": int(tot), "win_rate": win_rate})

state_stats = pd.DataFrame(stats)

GEOJSON_PATH = "brazil-states.geojson"
try:
    gdf_states = gpd.read_file(GEOJSON_PATH)
except Exception as e:
    st.error(f"Erro ao carregar GeoJSON (substitua por arquivo local se necessário). Erro: {e}")
    gdf_states = None

if gdf_states is not None:
    # dicionário sigla -> nome (PT) para mapear nomes do geojson
    BR_STATE_NAMES = {
        "AC": "Acre","AL": "Alagoas","AM": "Amazonas","AP": "Amapá","BA": "Bahia",
        "CE": "Ceará","DF": "Distrito Federal","ES": "Espírito Santo","GO": "Goiás",
        "MA": "Maranhão","MG": "Minas Gerais","MS": "Mato Grosso do Sul","MT": "Mato Grosso",
        "PA": "Pará","PB": "Paraíba","PE": "Pernambuco","PI": "Piauí","PR": "Paraná",
        "RJ": "Rio de Janeiro","RN": "Rio Grande do Norte","RO": "Rondônia","RR": "Roraima",
        "RS": "Rio Grande do Sul","SC": "Santa Catarina","SE": "Sergipe","SP": "São Paulo","TO": "Tocantins"
    }
    name_to_sigla = {v: k for k, v in BR_STATE_NAMES.items()}

    # identificar coluna de nome no geojson
    possible_name_cols = [c for c in gdf_states.columns if c.lower() in ("name", "nome", "name_")]
    if possible_name_cols:
        name_col = possible_name_cols[0]
    else:
        name_col = next((c for c in gdf_states.columns if "state" in c.lower()), None)

    if name_col is None:
        st.error("Não foi possível identificar coluna de nomes no GeoJSON.")
    else:
        def map_name_to_sigla(n):
            if pd.isna(n): return None
            s = str(n).strip()
            if s in name_to_sigla: return name_to_sigla[s]
            # tentativa sem acentos / comparações básicas
            s_norm = s.lower().translate(str.maketrans("áàãâéêíóôõúç","aaaaeeiooouc"))
            for k in name_to_sigla:
                k_norm = k.lower().translate(str.maketrans("áàãâéêíóôõúç","aaaaeeiooouc"))
                if k_norm == s_norm:
                    return name_to_sigla[k]
            return None

        gdf_states['sigla'] = gdf_states[name_col].apply(map_name_to_sigla)

        # merge com estatísticas por sigla
        gdf_merged = gdf_states.merge(state_stats, on='sigla', how='left')

        # coluna para plot (win_rate entre 0 e 1)
        gdf_merged['win_rate_plot'] = gdf_merged['win_rate'].astype(float)

        # plot com cmap vermelho->verde (RdYlGn)
        fig_map, ax = plt.subplots(1, 1, figsize=(5, 4))
        cmap_name = "RdYlGn"
        gdf_merged.plot(
            column='win_rate_plot',
            cmap=cmap_name,
            linewidth=0.6,
            edgecolor='black',
            missing_kwds={
                "color": "lightgrey",
                "edgecolor": "white",
                "hatch": "///",
                "label": "Sem dados"
            },
            vmin=0,
            vmax=1,
            ax=ax
        )

        ax.axis('off')
        # colorbar
        from matplotlib import colors
        sm = plt.cm.ScalarMappable(cmap=plt.cm.get_cmap(cmap_name), norm=colors.Normalize(vmin=0, vmax=1))
        sm.set_array([])
        cbar = fig_map.colorbar(sm, ax=ax, shrink=0.5)

        # exibe no Streamlit (dentro da coluna col2)

# cria dataframe "long" com stats por time
teams = pd.concat([
    df_filter[['mandante', 'chutes_mandante', 'impedimentos_mandante']].rename(columns={
        'mandante': 'time', 
        'chutes_mandante': 'chutes_no_gol', 
        'impedimentos_mandante': 'impedimentos'
    }),
    df_filter[['visitante', 'chutes_visitante', 'impedimentos_visitante']].rename(columns={
        'visitante': 'time', 
        'chutes_visitante': 'chutes_no_gol', 
        'impedimentos_visitante': 'impedimentos'
    })
])

# calcula média por time
stats = teams.groupby('time')[['chutes_no_gol', 'impedimentos']].mean().reset_index()

# obtém dados do time selecionado
time_data = stats[stats['time'] == time].iloc[0]
sizes = [time_data['chutes_no_gol'], time_data['impedimentos']]
labels = ['Ataques (Chutes no Gol)', 'Impedimentos (ataques perdidos)']

# plot gráfico de rosca
fig_faltas, ax = plt.subplots(figsize=(3,3))
ax.pie(
    sizes,
    labels=labels,
    autopct='%1.1f%%',
    startangle=90,
    colors=['#1f77b4', '#ff7f0e'],
    wedgeprops={'width':0.6, 'edgecolor':'white'}
)












with st.container():
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.popover(f"Top 5 arenas com mais vitórias de {time}"):
            # Filtrar jogos do time em que venceu
            df_vitorias = df_filter[df_filter['resultado'] == time]
            # Contar vitórias por arena
            vitórias_por_arena = df_vitorias.groupby('arena').size().sort_values(ascending=False).head(5)
            # Exibir
            st.table(vitórias_por_arena)

        st.subheader("Resultados em Casa e Fora (%)")
        st.plotly_chart(fig_resultado, use_container_width=True)
 
        st.subheader("Gols por intervalos de tempo")
        with st.container():
            st.plotly_chart(fig_gols, use_container_width=True)
        a="""  st.subheader("Média de saldo de gols")
        col_casa1, col_casa2, col_casa3= st.columns(3)
              
        with col_casa1:
            st.metric(label='1° tempo', value=(df_filter.loc[df_filter['mandante'].isin([time]), 'saldo_de_gols_1_tempo_mandante'].sum()+df_filter.loc[df_filter['visitante'].isin([time]), 'saldo_de_gols_1_tempo_visitante'].sum()))
        with col_casa2:
            st.metric(label='2° tempo', value=(df_filter.loc[df_filter['mandante'].isin([time]), 'saldo_de_gols_2_tempo_mandante'].sum()+df_filter.loc[df_filter['visitante'].isin([time]), 'saldo_de_gols_2_tempo_visitante'].sum()))
        with col_casa3:
            st.metric(label='Total', value=total_gols-total_gols_tomados)
 """
    with col2:

        st.subheader('Ataques perdidos por impedimento')
        st.pyplot(fig_faltas)

        st.subheader('Taxa de aproveitamento por estado')
        st.pyplot(fig_map)

    with col3:
        
        with st.popover("Comparar Aproveitamento"):
            st.dataframe(df_aproveitamento, use_container_width=True, hide_index=True)
        
        st.subheader('Resultado por chutes no gol')
        st.plotly_chart(fig_chutes, use_container_width=True)

        st.subheader('Pontos acumulados por rodada')
        st.plotly_chart(fig, use_container_width=True)

