import requests
import json
import pandas as pd

def exercicio_9():
    print("\n" + "="*50)
    print("EXERCÍCIO 9 — API IBGE")
    print("="*50)
 
    url_estados = 'https://servicodados.ibge.gov.br/api/v1/localidades/estados'
 
    response = requests.get(url_estados, timeout=10)
    response.raise_for_status()
    estados = response.json()
 
    print(f'Total de estados retornados: {len(estados)}')
    print('\nExemplo do primeiro registro:')
    print(json.dumps(estados[0], indent=2, ensure_ascii=False))
 
    registros = []
    for estado in estados:
        registros.append({
            'sigla':  estado['sigla'],
            'nome':   estado['nome'],
            'regiao': estado['regiao']['nome']
        })
 
    df_estados = pd.DataFrame(registros).sort_values('nome')
 
    print('\nEstados por região:')
    print(df_estados.groupby('regiao').size().sort_values(ascending=False))
 
    print('\nEstados do Centro-Oeste:')
    co = df_estados[df_estados['regiao'] == 'Centro-Oeste']
    print(co.to_string(index=False))
 
    # Desafio: municípios do DF
    url_municipios = 'https://servicodados.ibge.gov.br/api/v1/localidades/estados/DF/municipios'
    muns = requests.get(url_municipios, timeout=10).json()
    print(f'\nMunicípios no DF: {len(muns)}')
    for m in muns:
        print(' -', m['nome'])

if __name__ == '__main__':
    exercicio_9()   
