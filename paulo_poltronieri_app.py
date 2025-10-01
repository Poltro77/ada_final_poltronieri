# -*- coding: utf-8 -*-


# dependencias:
import kagglehub
import pandas as pd
import os
import csv
import datetime
from kagglehub import KaggleDatasetAdapter

import kagglehub

# Download
path = kagglehub.dataset_download("spscientist/students-performance-in-exams")

print("Path to dataset files:", path)

import os

arquivo = os.path.join(path, 'StudentsPerformance.csv')
print(arquivo)

df = pd.read_csv(arquivo)
df.lunch.head(10)

import pandas as pd

# Criação do DataFrame
df = pd.DataFrame(columns=["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

def inserir_aluno(df, novo_aluno):
    # # Validação:
    campos_obrigatorios = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"]

    for campo in campos_obrigatorios:

        if campo not in novo_aluno or not str(novo_aluno.get(campo, '')).strip():

            raise ValueError(f"Campo obrigatório ausente ou vazio: {campo}")

    # inserir

    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df

# Dados do novo aluno
novo_aluno = {
    "gender": "female",
    "race/ethnicity": "group B",
    "parental level of education": "bachelor's degree",
    "lunch": "standard",
    "test preparation course": "none",
    "math score": 85,
    "reading score": 90,
    "writing score": 92
}

df = inserir_aluno(df, novo_aluno)
print(df)

import pandas as pd
import math

# CREATE (Corrigida)

def inserir_aluno(df, novo_aluno):
    campos_obrigatorios = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"]

    for campo in campos_obrigatorios:
        # Validação: Verifica se a chave está faltando ou se o valor é vazio/nulo
        if campo not in novo_aluno or not str(novo_aluno.get(campo, '')).strip():
            raise ValueError(f"Campo obrigatório ausente ou vazio: {campo}")

    # Inserção
    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df


# FUNÇÃO READ (Buscar Alunos com Filtro e Paginação)

def buscar_alunos(df, math_score=None, pagina=1, tamanho_pagina=5):


    # Filtro
    df_filtrado = df.copy()
    if math_score is not None:

        try:
            score = int(math_score)
            df_filtrado = df_filtrado[df_filtrado['math score'] == score]
        except ValueError:
            raise ValueError("O 'math_score' deve ser um número inteiro.")

    # --- Paginação ---

    total_registros = len(df_filtrado)

    if total_registros == 0:
        return {
            'data': pd.DataFrame(columns=df.columns),
            'total_registros': 0,
            'total_paginas': 0,
            'pagina_atual': 0
        }

    # Calcula o total de páginas necessário
    total_paginas = math.ceil(total_registros / tamanho_pagina)

    # Validação da página: garante que a página não é zero ou maior que o total
    if pagina < 1:
        pagina = 1
    if pagina > total_paginas:
        pagina = total_paginas

    # Calcula os índices de início e fim da página
    indice_inicio = (pagina - 1) * tamanho_pagina
    indice_fim = indice_inicio + tamanho_pagina

    # Aplica a paginação
    df_paginado = df_filtrado.iloc[indice_inicio:indice_fim]

    return {
        'data': df_paginado,
        'total_registros': total_registros,
        'total_paginas': total_paginas,
        'pagina_atual': pagina
    }


# Inicialização do DataFrame
df = pd.DataFrame(columns=["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

# 1. Populando o DataFrame com alguns dados para testar a busca
dados_alunos = [
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 85, "reading score": 90, "writing score": 92},
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 70, "reading score": 75, "writing score": 70},
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 88, "writing score": 90},
    {"gender": "m", "race/ethnicity": "D", "parental level of education": "a", "lunch": "f", "test preparation course": "c", "math score": 70, "reading score": 72, "writing score": 74},
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 95, "reading score": 98, "writing score": 99},
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 85, "reading score": 80, "writing score": 82},
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 85, "writing score": 85},
]

for aluno in dados_alunos:
    df = inserir_aluno(df, aluno)

print("--- DataFrame Inicial (7 Registros) ---")
print(df[['gender', 'math score']])


#  Exemplo de Busca: Todos os alunos com Math Score = 85 (Total de 4 registros)
#  E Paginação: Mostrar a Página 1 (com 2 registros por página)
print("\n=== BUSCA E PAGINAÇÃO: Math Score = 85 (Página 1 de 2) ===")
resultado_busca = buscar_alunos(df, math_score=85, pagina=1, tamanho_pagina=2)

print(f"Total de Registros Encontrados: {resultado_busca['total_registros']}")
print(f"Página Atual: {resultado_busca['pagina_atual']} de {resultado_busca['total_paginas']}\n")
print(resultado_busca['data'][['gender', 'math score', 'reading score']])


# Exemplo de Navegação: Ir para a Página 2
print("\n=== BUSCA E PAGINAÇÃO: Math Score = 85 (Página 2 de 2) ===")
resultado_pagina_2 = buscar_alunos(df, math_score=85, pagina=2, tamanho_pagina=2)
print(f"Página Atual: {resultado_pagina_2['pagina_atual']} de {resultado_pagina_2['total_paginas']}\n")
print(resultado_pagina_2['data'][['gender', 'math score', 'reading score']])

import pandas as pd
import math

# FUNÇÃO AUXILIAR: Gerar Próximo ID

def _proximo_id(df):
    """Gera o próximo ID sequencial baseado no maior ID existente."""
    if 'id' in df.columns and not df.empty:
        return df['id'].max() + 1
    return 1


# FUNÇÃO CREATE (Inserir Aluno - ATUALIZADA com ID)

def inserir_aluno(df, novo_aluno):
    campos_obrigatorios = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"]

    for campo in campos_obrigatorios:
        if campo not in novo_aluno or not str(novo_aluno.get(campo, '')).strip():
            raise ValueError(f"Campo obrigatório ausente ou vazio: {campo}")

    # Adiciona o ID ao novo aluno antes de inserir
    novo_aluno['id'] = _proximo_id(df)

    # Inserção
    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df


#  FUNÇÃO READ (Buscar Alunos - Sem alterações)


def buscar_alunos(df, math_score=None, pagina=1, tamanho_pagina=5):

    df_filtrado = df.copy()
    if math_score is not None:
        try:
            score = int(math_score)
            df_filtrado = df_filtrado[df_filtrado['math score'] == score]
        except ValueError:
            raise ValueError("O 'math_score' deve ser um número inteiro.")

    total_registros = len(df_filtrado)
    if total_registros == 0:
        return {'data': pd.DataFrame(columns=df.columns), 'total_registros': 0, 'total_paginas': 0, 'pagina_atual': 0}

    total_paginas = math.ceil(total_registros / tamanho_pagina)
    pagina = max(1, min(pagina, total_paginas)) # Garante que a página é válida

    indice_inicio = (pagina - 1) * tamanho_pagina
    indice_fim = indice_inicio + tamanho_pagina

    df_paginado = df_filtrado.iloc[indice_inicio:indice_fim]

    return {
        'data': df_paginado,
        'total_registros': total_registros,
        'total_paginas': total_paginas,
        'pagina_atual': pagina
    }


#  FUNÇÃO UPDATE (Atualizar Campos)

def atualizar_aluno(df, aluno_id, campos_para_atualizar):
    """
    Atualiza campos de um aluno específico usando o ID.

    :param df: DataFrame com os dados dos alunos.
    :param aluno_id: ID do aluno a ser atualizado.
    :param campos_para_atualizar: Dicionário {campo: novo_valor} com as mudanças.
    :return: DataFrame atualizado.
    """

    # Localiza o índice do aluno
    indice_aluno = df[df['id'] == aluno_id].index

    if indice_aluno.empty:
        raise ValueError(f"Aluno com ID {aluno_id} não encontrado para atualização.")

    # Pega o primeiro (e único) índice encontrado
    idx = indice_aluno[0]

    # Valida e aplica as atualizações
    colunas_validas = df.columns.tolist()

    for campo, novo_valor in campos_para_atualizar.items():
        # Validação: Verifica se o campo existe no DataFrame
        if campo not in colunas_validas:
            print(f"Aviso: Campo '{campo}' não existe e foi ignorado.")
            continue

        # Validação: Não permitir alteração do ID
        if campo == 'id':
            print("Aviso: O campo 'id' não pode ser alterado e foi ignorado.")
            continue

        # Aplica a atualização no DataFrame
        df.loc[idx, campo] = novo_valor

    print(f"Aluno com ID {aluno_id} atualizado com sucesso.")
    return df


# EXEMPLO DE USO DO UPDATE

# Inicialização do DataFrame e População (com ID)
df = pd.DataFrame(columns=["id", "gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

dados_alunos = [
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 85, "reading score": 90, "writing score": 92}, # ID 1
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 70, "reading score": 75, "writing score": 70}, # ID 2
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 88, "writing score": 90}, # ID 3
]

for aluno in dados_alunos:
    df = inserir_aluno(df, aluno)

print("--- DataFrame Antes do Update ---")
print(df[['id', 'gender', 'math score', 'test preparation course']])

# Executando o Update
# Vamos atualizar o aluno de ID 2: mudar o 'math score' de 70 para 99 e o 'test preparation course' para 'completed'.
campos_para_mudar = {
    "math score": 99,
    "test preparation course": "completed",
    "reading score": 100
}

df = atualizar_aluno(df, 2, campos_para_mudar)

# 3. Verificação Após o Update
print("\n--- DataFrame Após o Update no ID 2 ---")
print(df[['id', 'gender', 'math score', 'test preparation course', 'reading score']])

# 4. Tentativa de atualizar um ID inexistente
try:
    df = atualizar_aluno(df, 99, {"math score": 10})
except ValueError as e:
    print(f"\nErro de Atualização (Esperado): {e}")

import pandas as pd
import math


# FUNÇÃO DELETE (Remover por ID)

def remover_aluno(df, aluno_id):

    indices_para_remover = df[df['id'] == aluno_id].index

    # Validação: Verifica se o aluno existe
    if indices_para_remover.empty:
        raise ValueError(f"Aluno com ID {aluno_id} não encontrado para remoção.")

    #  Remoção: Usa o método drop() com os índices encontrados

    df_atualizado = df.drop(indices_para_remover)

    print(f"Aluno com ID {aluno_id} removido com sucesso.")
    return df_atualizado.reset_index(drop=True) # Resetamos o índice para manter a ordem limpa



# EXEMPLO DE USO DO DELETE

# Inicialização e População do DataFrame (Usaremos os IDs 1, 2 e 3)
df = pd.DataFrame(columns=["id", "gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

# Função auxiliar para simular a criação dos dados
def _proximo_id(df):
    if 'id' in df.columns and not df.empty: return df['id'].max() + 1
    return 1

def inserir_aluno(df, novo_aluno):
    novo_aluno['id'] = _proximo_id(df)
    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df

dados_alunos = [
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 85, "reading score": 90, "writing score": 92}, # ID 1
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 70, "reading score": 75, "writing score": 70}, # ID 2
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 88, "writing score": 90}, # ID 3
]

for aluno in dados_alunos:
    df = inserir_aluno(df, aluno)

print("--- DataFrame Antes da Remoção ---")
print(df[['id', 'gender', 'math score']])

# Executando o Delete: Remover o aluno com ID 2
df = remover_aluno(df, 2)

# Verificação Após a Remoção
print("\n--- DataFrame Após a Remoção do ID 2 ---")
print(df[['id', 'gender', 'math score']])
print(f"\nTotal de registros: {len(df)}")

# Tentativa de remover um ID inexistente
try:
    df = remover_aluno(df, 99)
except ValueError as e:
    print(f"\nErro de Remoção (Esperado): {e}")

import pandas as pd
import math

#Ranking

def ranking_por_media(df):

    # Converte as colunas de notas para tipo numérico, se necessário
    score_cols = ['math score', 'reading score', 'writing score']
    for col in score_cols:
        # Usa pd.to_numeric com 'coerce' para transformar valores não numéricos em NaN (se houver)
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Calcula a média usando o método .mean() sobre o eixo 1 (linhas)
    df['average_score'] = df[score_cols].mean(axis=1)

    print("\n--- ANÁLISE: CÁLCULO DE MÉDIA ---")
    print("Média de notas ('average_score') calculada para todos os alunos.")
    return df

#  Função top_n_alunos definida no mesmo nível de indentação
def top_n_alunos(df, n=10):

    if 'average_score' not in df.columns:
        raise ValueError("A coluna 'average_score' não foi encontrada. Execute a função ranking_por_media(df) primeiro.")

    # 1. Ordena o DataFrame pela 'average_score' em ordem decrescente
    # Cria uma cópia para garantir que a ordenação não afeta o DataFrame original se ele for usado novamente
    df_ordenado = df.sort_values(by='average_score', ascending=False).copy()

    # 2. Seleciona as N primeiras linhas
    df_top_n = df_ordenado.head(n)

    print(f"\n--- ANÁLISE: TOP {n} ALUNOS ---")
    print(f"Top {n} alunos retornados com sucesso.")
    return df_top_n.reset_index(drop=True)


# EXECUÇÃO

df_rankeado = ranking_por_media(df.copy())


# Obtenha os 10 melhores alunos (ou menos, se houver menos registros)
top_10 = top_n_alunos(df_rankeado, n=10)


# Exibe os resultados
print("\nDataFrame com a Coluna 'average_score' Adicionada (Primeiras 5 Linhas):")
print(df_rankeado[['id', 'math score', 'reading score', 'writing score', 'average_score']].head())


print("\nRANKING: TOP 10 ALUNOS POR MÉDIA GERAL")
print("---------------------------------------")
print(top_10[['id', 'math score', 'reading score', 'writing score', 'average_score']])
print("---------------------------------------")

# --- EXECUÇÃO: FILTRO POR GÊNERO E NOTA (CORREÇÃO FINAL) ---

print("\n\n=== FILTRO POR GÊNERO E NOTA (CORRIGIDO) ===")

# Definição dos filtros (Lógica AND):
# 1. Gênero deve ser igual a 'f' (Feminino)
# 2. Math Score deve ser maior ou igual a 85
filtros_combinados = [
    {'coluna': 'gender', 'operador': '==', 'valor': 'f'},
    {'coluna': 'math score', 'operador': '>=', 'valor': 85}
]

# Execução da função de busca condicional
resultado_filtrado = buscar_alunos_condicional(
    df.copy(), # Usa uma cópia para garantir a segurança da operação
    filtros=filtros_combinados,
    tamanho_pagina=10
)

# Exibição do resultado
print(f"\nTotal de Registros Encontrados (Feminino E Math Score >= 85): {resultado_filtrado['total_registros']}")

if resultado_filtrado['total_registros'] > 0:
    print("\nAlunos encontrados:")
    print(resultado_filtrado['data'][['id', 'gender', 'math score', 'reading score', 'writing score']])
else:
    print("Nenhum aluno encontrado que satisfaça ambas as condições.")

# --- Exemplo de Ranking após filtro ---
df_rankeado = ranking_por_media(df.copy())
print("\nRANKING GERAL (TOP 3):")
print(top_n_alunos(df_rankeado, n=3)[['id', 'gender', 'average_score']])

import pandas as pd
import numpy as np



# DataFrame já populado anteriormente
df = pd.DataFrame(columns=["id", "gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

def _proximo_id(df):
    """Gera o próximo ID sequencial baseado no maior ID existente."""
    if 'id' in df.columns and not df.empty:
        # Garante que 'id' é numérico antes de chamar max()
        return df['id'].astype(int).max() + 1
    return 1

def inserir_aluno(df, novo_aluno):
    # Simplificado para o exemplo
    novo_aluno['id'] = _proximo_id(df)
    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df

dados_alunos = [
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 85, "reading score": 90, "writing score": 92}, # ID 1
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 70, "reading score": 75, "writing score": 70}, # ID 2
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 88, "writing score": 90}, # ID 3
    {"gender": "m", "race/ethnicity": "D", "parental level of education": "a", "lunch": "f", "test preparation course": "c", "math score": 60, "reading score": 65, "writing score": 62}, # ID 4
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 95, "reading score": 98, "writing score": 99}, # ID 5
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 80, "reading score": 80, "writing score": 82}, # ID 6
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 78, "reading score": 85, "writing score": 85}, # ID 7
]

for aluno in dados_alunos:
    df = inserir_aluno(df, aluno)



# 1. FUNÇÃO PARA CALCULAR A MÉDIA

def ranking_por_media(df):
    """Calcula a média de score (math, reading, writing) para cada aluno."""
    # Converte as colunas de notas para tipo numérico
    score_cols = ['math score', 'reading score', 'writing score']
    for col in score_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce') # 'coerce' transforma não-números em NaN

    # Calcula a média usando .mean() sobre o eixo 1 (linhas)
    df['average_score'] = df[score_cols].mean(axis=1)

    return df

# 2. FUNÇÃO PARA OBTER O TOP N


def top_n_alunos(df, n=5):

    if 'average_score' not in df.columns:
        # Tenta calcular se a coluna não existir
        df = ranking_por_media(df)
        if 'average_score' not in df.columns:
             raise ValueError("A coluna 'average_score' não foi encontrada. Verifique se o cálculo foi bem-sucedido.")


    # Ordena o DataFrame pela 'average_score' em ordem decrescente
    df_ordenado = df.sort_values(by='average_score', ascending=False)

    # Seleciona as N primeiras linhas
    df_top_n = df_ordenado.head(n)

    print(f"Top {n} alunos (por média) retornados com sucesso.")

    # Retorna as colunas relevantes para visualização
    return df_top_n[['id', 'gender', 'race/ethnicity', 'average_score', 'math score', 'reading score', 'writing score']].reset_index(drop=True)

# FUNÇÃO PARA RANKING POR GRUPO (ESTATÍSTICAS GERAIS)


def ranking_por_media_e_grupo(df, grupo='race/ethnicity'):
    """
    Calcula e ranqueia a média geral de notas por um grupo especificado.

    :param df: DataFrame com a coluna 'average_score' calculada.
    :param grupo: Nome da coluna categórica para agrupar (ex: 'gender', 'race/ethnicity').
    :return: DataFrame contendo o ranking de médias por grupo.
    """
    if grupo not in df.columns:
        raise ValueError(f"A coluna de agrupamento '{grupo}' não existe no DataFrame.")

    if 'average_score' not in df.columns:
        # Tenta calcular se a coluna não existir
        df = ranking_por_media(df)
        if 'average_score' not in df.columns:
             raise ValueError("O cálculo da 'average_score' falhou. Verifique os dados das notas.")


    # 1. Agrupa pelo campo 'grupo' e calcula a média da 'average_score'
    ranking_grupos = df.groupby(grupo)['average_score'].mean().reset_index()

    # 2. Renomeia a coluna da média para clareza
    ranking_grupos.rename(columns={'average_score': 'media_do_grupo'}, inplace=True)

    # 3. Ordena o ranking pela média decrescente
    ranking_grupos = ranking_grupos.sort_values(by='media_do_grupo', ascending=False).reset_index(drop=True)

    print(f"Ranking de média geral por grupo ('{grupo}') calculado com sucesso.")
    return ranking_grupos

# EXEMPLOS DE USO

#  média geral
df_com_media = ranking_por_media(df.copy()) # Usa uma cópia para não afetar o original

print("--- DataFrame com Média Calculada ---")
print(df_com_media[['id', 'math score', 'reading score', 'writing score', 'average_score']].head())
print("-" * 50)

# Mostrar o TOP 3 alunos por média
top_3 = top_n_alunos(df_com_media, n=3)
print("\n### Top 3 Alunos por Média Geral ###")
print(top_3)
print("-" * 50)

# Ranking de Média por Raça/Etnia
ranking_etnia = ranking_por_media_e_grupo(df_com_media, grupo='race/ethnicity')
print("\n### Ranking de Média por Raça/Etnia ###")
print(ranking_etnia)
print("-" * 50)

# Ranking de Média por Gênero
ranking_genero = ranking_por_media_e_grupo(df_com_media, grupo='gender')
print("\n### Ranking de Média por Gênero ###")
print(ranking_genero)
print("-" * 50)

import pandas as pd
import os
from datetime import datetime

# --- Funções do Ranking (Reutilizadas do passo anterior) ---

def ranking_por_media(df):
    score_cols = ['math score', 'reading score', 'writing score']
    for col in score_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df['average_score'] = df[score_cols].mean(axis=1)
    return df

def top_n_alunos(df, n=5):
    if 'average_score' not in df.columns:
        df = ranking_por_media(df)
    df_ordenado = df.sort_values(by='average_score', ascending=False)
    df_top_n = df_ordenado.head(n)
    return df_top_n[['id', 'gender', 'race/ethnicity', 'average_score', 'math score', 'reading score', 'writing score']].reset_index(drop=True)

def ranking_por_media_e_grupo(df, grupo='race/ethnicity'):
    if grupo not in df.columns:
        raise ValueError(f"A coluna de agrupamento '{grupo}' não existe no DataFrame.")
    if 'average_score' not in df.columns:
        df = ranking_por_media(df)
    ranking_grupos = df.groupby(grupo)['average_score'].mean().reset_index()
    ranking_grupos.rename(columns={'average_score': 'media_do_grupo'}, inplace=True)
    ranking_grupos = ranking_grupos.sort_values(by='media_do_grupo', ascending=False).reset_index(drop=True)
    return ranking_grupos

# --- Dados de Exemplo (Reutilizados do passo anterior) ---

df = pd.DataFrame(columns=["id", "gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course", "math score", "reading score", "writing score"])

def _proximo_id(df):
    if 'id' in df.columns and not df.empty:
        return df['id'].astype(int).max() + 1
    return 1

def inserir_aluno(df, novo_aluno):
    novo_aluno['id'] = _proximo_id(df)
    df = pd.concat([df, pd.DataFrame([novo_aluno])], ignore_index=True)
    return df

dados_alunos = [
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 85, "reading score": 90, "writing score": 92}, # ID 1
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 70, "reading score": 75, "writing score": 70}, # ID 2
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 85, "reading score": 88, "writing score": 90}, # ID 3
    {"gender": "m", "race/ethnicity": "D", "parental level of education": "a", "lunch": "f", "test preparation course": "c", "math score": 60, "reading score": 65, "writing score": 62}, # ID 4
    {"gender": "f", "race/ethnicity": "A", "parental level of education": "h", "lunch": "s", "test preparation course": "n", "math score": 95, "reading score": 98, "writing score": 99}, # ID 5
    {"gender": "m", "race/ethnicity": "B", "parental level of education": "b", "lunch": "s", "test preparation course": "c", "math score": 80, "reading score": 80, "writing score": 82}, # ID 6
    {"gender": "f", "race/ethnicity": "C", "parental level of education": "m", "lunch": "f", "test preparation course": "n", "math score": 78, "reading score": 85, "writing score": 85}, # ID 7
]

for aluno in dados_alunos:
    df = inserir_aluno(df, aluno)

# 1. Preparar os DataFrames de Relatório
df_com_media = ranking_por_media(df.copy())
df_top_alunos = top_n_alunos(df_com_media, n=3)
df_ranking_etnia = ranking_por_media_e_grupo(df_com_media, grupo='race/ethnicity')
df_ranking_genero = ranking_por_media_e_grupo(df_com_media, grupo='gender')



# FUNÇÃO DE EXPORTAÇÃO PARA CSV

def exportar_para_csv(df_relatorio, nome_base_arquivo, diretorio_saida='relatorios'):

    # Cria o diretório de saída se ele não existir
    os.makedirs(diretorio_saida, exist_ok=True)

    # Gera um timestamp para garantir que o nome do arquivo seja único
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"{nome_base_arquivo}_{timestamp}.csv"
    caminho_completo = os.path.join(diretorio_saida, nome_arquivo)

    # Exporta o DataFrame para CSV

    df_relatorio.to_csv(caminho_completo, index=False, encoding='utf-8')

    return caminho_completo


# EXEMPLOS DE USO DA EXPORTAÇÃO


print("--- Exportando Relatórios para CSV ---")

# Exportar Top N Alunos
caminho_top_n = exportar_para_csv(df_top_alunos, 'ranking_top_alunos')
print(f"Relatório 'Top N Alunos' salvo em: {caminho_top_n}")

# Exportar Ranking por Etnia
caminho_etnia = exportar_para_csv(df_ranking_etnia, 'ranking_por_etnia')
print(f"Relatório 'Ranking por Etnia' salvo em: {caminho_etnia}")

# Exportar Ranking por Gênero
caminho_genero = exportar_para_csv(df_ranking_genero, 'ranking_por_genero')
print(f"Relatório 'Ranking por Gênero' salvo em: {caminho_genero}")

# Você pode verificar se os arquivos foram criados no subdiretório 'relatorios'