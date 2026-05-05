import requests
import pandas as pd

def exercicio_5():

    print("\n" + "="*50)
    print("EXERCÍCIO 5 — API ViaCEP")
    print("="*50)
 
    def consultar_cep(cep):
        cep = cep.replace('-', '').replace(' ', '')
        url = f'https://viacep.com.br/ws/{cep}/json/'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        dados = response.json()
        if 'erro' in dados:
            print(f'CEP {cep} não encontrado')
            return None
        return dados
 
    ceps = ['70040-020', '01310-100', '30112-000']  # Brasília, SP, BH
 
    registros = []
    for cep in ceps:
        dados = consultar_cep(cep)
        if dados:
            registros.append({
                'cep':        dados['cep'],
                'logradouro': dados['logradouro'],
                'bairro':     dados['bairro'],
                'cidade':     dados['localidade'],
                'uf':         dados['uf']
            })
 
    df = pd.DataFrame(registros)
    print(df.to_string(index=False))

if __name__ == '__main__':
    exercicio_5()