import pandas as pd

df = pd.read_csv('noise/str/str_0.4.csv')

mapeamento_times = {
    'Sport': 'Sport',
    'Flamengo': 'Flamengo',
    'Coritiba': 'Coritiba',
    'Bragantino': 'Bragantino',
    'Gremio': 'Gremio',
    'Botafogo-RJ': 'Botafogo-RJ',
    'Atletico-GO': 'Atletico-GO',
    'Vasco': 'Vasco',
    'Sao Paulo': 'Sao Paulo',
    'Corinthians': 'Corinthians',
    'Palmeiras': 'Palmeiras',
    'Fluminense': 'Fluminense',
    'Santos': 'Santos',
    'Atletico-MG': 'Atletico-MG',
    'Ceara': 'Ceara',
    'Internacional': 'Internacional',
    'Goias': 'Goias',
    'Athletico-PR': 'Athletico-PR',
    'Bahia': 'Bahia',
    'Fortaleza': 'Fortaleza',
    'Cuiaba': 'Cuiaba',
    'Chapecoense': 'Chapecoense',
    '1': '1',
    'Juventude': 'Juventude',
    'America-MG': 'America-MG',
    'Avai': 'Avai',
    'Cruzeiro': 'Cruzeiro',
    'São Paulo': 'Sao Paulo',
    'América-MG': 'America-MG',
    'Fortaleza FC': 'Fortaleza',
    'EC Bahia': 'Bahia',
    'Atlético-PR': 'Athletico-PR',
    'RB Bragantino': 'Bragantino',
    'Goiás': 'Goias',
    'EC Juventude': 'Juventude',
    'Goiás EC': 'Goias',
    'Coritiba FC': 'Coritiba',
    'Atletico Goianiense': 'Atletico-GO',
    'Botafogo': 'Botafogo-RJ',
    'Ceará SC': 'Ceara',
    'Vasco Da Gama RJ': 'Vasco',
    'Santos FC': 'Santos',
    'Atlético-GO': 'Atletico-GO',
    'Botafogo RJ': 'Botafogo-RJ',
    'Cuiabá-MT': 'Cuiaba',
    'Avaí FC': 'Avai',
    'Atletico Mineiro': 'Atletico-MG',
    'America MG': 'America-MG',
    'Athletico Paranaense': 'Athletico-PR',
    'Atlético-MG': 'Atletico-MG',
    'Vasco da Gama': 'Vasco',
    'Grêmio': 'Gremio',
    'Sport Recife': 'Sport'
}
mapeamento_estadios = {
    # Mapeamentos diretos e com pequenas variações
    'Adelmar da Costa Carvalho': 'Adelmar da Costa Carvalho',
    ' Maracanã': ' Maracanã',
    ' Couto Pereira': ' Couto Pereira',
    'Nabizão': 'Nabizão',
    'nabizão': 'Nabizão',
    'Arena do Grêmio': 'Arena do Grêmio',
    'arena do grêmio': 'Arena do Grêmio',
    'Estádio Nilton Santos': 'Estádio Nilton Santos',
    'Estádio Antônio Accioly': 'Estádio Antônio Accioly',
    'Estádio Vasco da Gama': 'Estádio Vasco da Gama',
    ' Morumbi': ' Morumbi',
    'Neo Química Arena': 'Neo Química Arena',
    'Neo Química Arena ': 'Neo Química Arena',
    'neo química arena': 'Neo Química Arena',
    'Allianz Parque': 'Allianz Parque',
    'allianz parque': 'Allianz Parque',
    'Estádio Urbano Caldeira': 'Estádio Urbano Caldeira',
    ' Mineirão': ' Mineirão',
    'Arena Castelão': 'Arena Castelão',
    'Estádio José Pinheiro Borda': 'Estádio José Pinheiro Borda',
    'Estádio da Serrinha': 'Estádio da Serrinha',
    'Estádio Nacional de Brasília': 'Estádio Nacional de Brasília',
    'Estádio Joaquim Américo Guimarães': 'Estádio Joaquim Américo Guimarães',
    'Itaipava Arena Fonte Nova': 'Itaipava Arena Fonte Nova',
    'Estádio Olímpico Pedro Ludovico Teixeira': 'Estádio Olímpico Pedro Ludovico Teixeira',
    'Estádio de Pituaçu': 'Estádio de Pituaçu',
    'Arena Pantanal': 'Arena Pantanal',
    'arena pantanal': 'Arena Pantanal',
    'Arena Condá': 'Arena Condá',
    'arena condá': 'Arena Condá',
    '1': '1',
    ' Alfredo Jaconi': ' Alfredo Jaconi',
    'Estádio Raimundo Sampaio': 'Estádio Raimundo Sampaio',
    'Estádio do Governo do Estado de Goiás (Serra Dourada)': 'Estádio do Governo do Estado de Goiás (Serra Dourada)',
    'Estádio Municipal General Raulino de Oliveira': 'Estádio Municipal General Raulino de Oliveira',
    'Arena de Pernambuco': 'Arena de Pernambuco',
    'Arena Barueri': 'Arena Barueri',
    'arena barueri': 'Arena Barueri',
    ' Ressacada': ' Ressacada',
    'Estádio Hailé Pinheiro - Serrinha': 'Estádio Hailé Pinheiro - Serrinha',
    'Ligga Arena': 'Ligga Arena', # Ligga Arena está na lista 1, então mapeia para si mesmo. Outra opção seria mapear para 'Estádio Joaquim Américo Guimarães'.
    'Estádio Municipal Parque do Sabiá': 'Estádio Municipal Parque do Sabiá',
    'Luso-Brasileiro': 'Luso-Brasileiro',
    'Arena MRV': 'Arena MRV',
    'Vila Capanema': 'Vila Capanema',
    'Estádio Presidente Vargas': 'Estádio Presidente Vargas',
    'Arena BRB Mané Garrincha': 'Arena BRB Mané Garrincha',
    'Kléber Andrade': 'Kléber Andrade',
    'Estádio Joaquim Henrique Nogueira-Arena do jacaré': 'Estádio Joaquim Henrique Nogueira-Arena do jacaré',
    
    # Mapeamentos de nomes populares/alternativos/antigos
    'Estádio Nabi Abi Chedid': 'Nabizão',
    'Estádio Beira-Rio': 'Estádio José Pinheiro Borda',
    'Estádio São Januário': 'Estádio Vasco da Gama',
    ' Parque Antártica*(PF)': 'Allianz Parque',
    'Palestra Itália': 'Allianz Parque',
    'Parque Antártica': 'Allianz Parque',
    ' Parque Antártica': 'Allianz Parque'
}
mapeamento_tecnicos = {

    # Nomes que são iguais ou muito similares em ambas as listas
    'J. Ribeiro Ventura': 'J. Ribeiro Ventura', 'R. Ceni': 'R. Ceni',
    'J. Bertagnoli': 'J. Bertagnoli', 'M. Nogueira Barbieri': 'M. Nogueira Barbieri',
    'Renato Gaúcho': 'Renato Gaúcho', 'E. de Souza Barroca': 'E. de Souza Barroca',
    'M. Ribeiro Cabo': 'M. Ribeiro Cabo', 'V. Luxemburgo da Silva': 'V. Luxemburgo da Silva',
    'F. Diniz Silva': 'F. Diniz Silva', 'V. Carmo Mancini': 'V. Carmo Mancini',
    'A. Moreira Ferreira': 'A. Moreira Ferreira', 'M. de Oliveira': 'M. de Oliveira',
    'A. Stival': 'A. Stival', 'J. Sampaoli Moya': 'J. Sampaoli Moya', 'A. Faganello': 'A. Faganello',
    'A. da Silva Braga': 'A. da Silva Braga', 'G. Ramos da Silva': 'G. Ramos da Silva',
    'A. Ferreira': 'A. Ferreira', 'P. Autuori de Mello': 'P. Autuori de Mello',
    'L. Cavalcanti': 'L. Cavalcanti', 'E. Alves Moreira': 'E. Alves Moreira',
    'L. Flávio': 'L. Flávio', 'M. Vizolli': 'M. Vizolli', 'A. César': 'A. César',
    'G. Morínigo': 'G. Morínigo', 'J. Desio': 'J. Desio', 'D. Pollo Barioni': 'D. Pollo Barioni',
    'D. Torrent Font': 'D. Torrent Font', 'O. Hellmann': 'O. Hellmann',
    'F. de Oliveira Conceição': 'F. de Oliveira Conceição', 'R. Machado Marques': 'R. Machado Marques',
    'E. Coudet': 'E. Coudet', 'D. Silvestre Júnior': 'D. Silvestre Júnior',
    'L. Porto Siqueira': 'L. Porto Siqueira', 'R. Menezes Hubner': 'R. Menezes Hubner',
    'T. Retzalff Nunes': 'T. Retzalff Nunes', 'E. de Barros': 'E. de Barros',
    'T. Mendes Larghi': 'T. Mendes Larghi', 'J. de Amorim Campos': 'J. de Amorim Campos',
    'L. Venker de Menezes': 'L. Venker de Menezes', 'Coelho': 'Coelho', 'B. Lazaroni': 'B. Lazaroni',
    'A. Grasselli': 'A. Grasselli', 'E. do Nascimento Souza': 'E. do Nascimento Souza',
    'R. Andrade Silva Sá Pinto': 'R. Andrade Silva Sá Pinto', 'F. Tenius': 'F. Tenius',
    'A. Lopes dos Santos': 'A. Lopes dos Santos', 'M. Fernandes': 'M. Fernandes',
    'E. Pacheco': 'E. Pacheco', 'E. Díaz': 'E. Díaz', 'L. De Souza': 'L. De Souza',
    'R. Henriques': 'R. Henriques', 'R. Marques Santana': 'R. Marques Santana',
    'C. Prates': 'C. Prates', 'M. Oliveira Chamusca': 'M. Oliveira Chamusca',
    'F. Mercier De Lucena': 'F. Mercier De Lucena', 'A. Valentim do Carmo Neto': 'A. Valentim do Carmo Neto',
    'H. Crespo': 'H. Crespo', 'F. Paiva Endres': 'F. Paiva Endres', '1': '1',
    'M. dos Santos Gonçalves': 'M. dos Santos Gonçalves', 'J. Vojvoda': 'J. Vojvoda',
    'L. Cirne Lima de Lorenzi': 'L. Cirne Lima de Lorenzi', 'S. Campos Junior': 'S. Campos Junior',
    'U. Louzer Filho': 'U. Louzer Filho', 'C. de Almeida': 'C. de Almeida', 'O. Loss': 'O. Loss',
    'A. Cardoso de Oliveira': 'A. Cardoso de Oliveira', 'C. Maldonado': 'C. Maldonado',
    'D. Aguirre Camblor': 'D. Aguirre Camblor', 'L. Iubel': 'L. Iubel', 'E. Zuma': 'E. Zuma',
    'M. Souza': 'M. Souza', 'J. M. Barreto Martins': 'J. M. Barreto Martins',
    'L. Scolari': 'L. Scolari', 'R. Severo': 'R. Severo', 'L. de Oliveira Preto': 'L. de Oliveira Preto',
    'G. Florentín': 'G. Florentín', 'D. Camargo': 'D. Camargo', 'D. Giacomini': 'D. Giacomini',
    'F. Carille': 'F. Carille', 'P. V. Rodrigues Gomes': 'P. V. Rodrigues Gomes',
    'R. Oliveira': 'R. Oliveira', 'A. Mohamed Matijevich': 'A. Mohamed Matijevich',
    'E. Baptista': 'E. Baptista', 'V. de Oliveira Lopes Pereira': 'V. de Oliveira Lopes Pereira',
    'P. Carvalho de Sousa': 'P. Carvalho de Sousa', 'F. Bustos': 'F. Bustos', 'L. Castro': 'L. Castro',
    'W. Araujo de Souza': 'W. Araujo de Souza', 'V. Severino': 'V. Severino', 'L. Gonçalves': 'L. Gonçalves',
    'S. Lobo': 'S. Lobo', 'J. Antonello': 'J. Antonello', 'L. González': 'L. González', 'O. Ribeiro': 'O. Ribeiro',
    'L. Ribeiro de Castro': 'L. Ribeiro de Castro', 'I. Abreu Vieira': 'I. Abreu Vieira',
    'P. Marques da Costa Filipe': 'P. Marques da Costa Filipe', 'E. Rodrigues de Ávila': 'E. Rodrigues de Ávila',
    'R. Alves Paiva': 'R. Alves Paiva', 'A. Zago': 'A. Zago', 'P. Turra': 'P. Turra',
    'P. Faria Caixinha': 'P. Faria Caixinha', 'W. Carvalho': 'W. Carvalho',
    'W. B. de Almeida': 'W. B. de Almeida', 'C. da Silva': 'C. da Silva',
    'T. Kosloski': 'T. Kosloski', 'A. Evangelista Macedo Freitas': 'A. Evangelista Macedo Freitas',
    'R. Díaz': 'R. Díaz', 'S. De Azevedo Correia': 'S. De Azevedo Correia',
    'B. Nascimento': 'B. Nascimento', 'M. J': 'M. J', 'A. Bacchi': 'A. Bacchi',
    'J. Mannarino': 'J. Mannarino', 'M. Henrique': 'M. Henrique', 'G. Dalzotto Bossle': 'G. Dalzotto Bossle',
    'L. Silvestre': 'L. Silvestre', 'C. Juarez Roth': 'C. Juarez Roth', 'D. Dabove': 'D. Dabove',
    'F. Seabra': 'F. Seabra', 'A. P. Mendes': 'A. P. Mendes', 'L. Calixto Zago': 'L. Calixto Zago',
    'F. J. Monteiro Almeida': 'F. J. Monteiro Almeida', 'W. O. de Carvalho': 'W. O. de Carvalho',
    'F. Lázaro Rodrigues Alves': 'F. Lázaro Rodrigues Alves', 'J. Branda': 'J. Branda',
    'L. Palavro Zanella': 'L. Palavro Zanella', 'N. da Silveira Júnior': 'N. da Silveira Júnior',
    'D. Sampaio de Azambuja': 'D. Sampaio de Azambuja', 'J. Gris Vila': 'J. Gris Vila',
    'F. Bento da Cunha': 'F. Bento da Cunha', 'V. Castanheira Penas': 'V. Castanheira Penas',
    'C. Salenave Santiago': 'C. Salenave Santiago',

    # Mapeamentos de nomes curtos/sobrenomes para nomes completos
    'Barroca': 'E. de Souza Barroca',
    'Menezes': 'L. Venker de Menezes',      # Mano Menezes
    'Fernandes': 'M. Fernandes',
    'Ferreira': 'A. Moreira Ferreira',      # Abel Ferreira
    'Pinto': 'R. Andrade Silva Sá Pinto',
    'Souza': 'E. do Nascimento Souza',      # Guto Ferreira
    'Turra': 'P. Turra',
    'Mancini': 'V. Carmo Mancini',
    'Lazaroni': 'B. Lazaroni',
    'Oliveira': 'M. de Oliveira',
    'Moreira': 'A. Moreira Ferreira',      # Apelido de Abel Ferreira
    'Junior': 'D. Silvestre Júnior',       # Dorival Júnior
    'Júnior': 'D. Silvestre Júnior',       # Dorival Júnior
    'Campos': 'J. de Amorim Campos',       # Jorginho Campos
    'Almeida': 'F. J. Monteiro Almeida',
    'Ventura': 'J. Ribeiro Ventura',
    'Caixinha': 'P. Faria Caixinha',
    'Nascimento': 'B. Nascimento',

    'Castro': 'L. Castro',
    'Stival': 'A. Stival',                 # Cuca
    'Hubner': 'R. Menezes Hubner',         # Roger Machado
    'Conceição': 'F. de Oliveira Conceição',
    'Barbieri': 'M. Nogueira Barbieri',
    'Desio': 'J. Desio',
    'Roth': 'C. Juarez Roth',
    'Marques': 'R. Machado Marques',
    'Filipe': 'P. Marques da Costa Filipe',
    'Díaz': 'R. Díaz',
    'Crespo': 'H. Crespo',
    'Silva': 'C. da Silva',
    'Gonçalves': 'L. Gonçalves',
    
    'nan': None # O valor 'nan' pode ser mapeado para None ou simplesmente ignorado
}
cols = ['mandante', 'visitante', 'arena', 'tecnico_visitante', 'tecnico_mandante']

for i in ['05', '1', '2', '4']:
    df = pd.read_csv(f'noise/str/str_0.{i}.csv')
    for col in cols:
        mapping = None
        if col in ("mandante", "visitante"):
            mapping = mapeamento_times
        elif col == "arena":
            mapping = mapeamento_estadios
        elif col in ("tecnico_mandante", "tecnico_visitante"):
            mapping = mapeamento_tecnicos

        if mapping:
            df[col] = df[col].map(mapping).fillna(df[col])
    df.to_csv(f'dfCorrigidos/str/str_0.{i}.csv')
