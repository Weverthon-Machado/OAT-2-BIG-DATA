import requests
import pandas as pd

def exercicio_6():

    print("\n" + "="*50)
    print("EXERCÍCIO 6 — Cotações de moedas")
    print("="*50)
 
    moedas = 'USD-BRL,EUR-BRL,GBP-BRL'
    url = f'https://economia.awesomeapi.com.br/last/{moedas}'
 
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    cotacoes = response.json()
 
    registros = []
    for chave, dados in cotacoes.items():
        registros.append({
            'moeda':    dados['name'],
            'compra':   float(dados['bid']),
            'variacao': float(dados['varBid']),
            'data':     dados['create_date']
        })
 
    df_moedas = pd.DataFrame(registros).sort_values('compra', ascending=False)
    print(df_moedas.to_string(index=False))
 
    maior_alta = df_moedas.loc[df_moedas['variacao'].idxmax()]
    print(f'\nMaior alta do dia: {maior_alta["moeda"]} ({maior_alta["variacao"]:+.4f})')

if __name__ == '__main__':
    exercicio_6()