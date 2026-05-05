import requests
import json
import pandas as pd
import time
from bs4 import BeautifulSoup
from datetime import datetime


def exercicio_3():
    print("\n" + "="*50)
    print("EXERCÍCIO 3 — Requisição POST com JSON")
    print("="*50)

    payload = {
        'nome': 'Weverthon',
        'linguagem': 'Python',
        'nivel': 'iniciante'
    }

    response = requests.post('https://httpbin.org/post', json=payload)
    dados = response.json()

    print('Dados enviados (campo json):')
    print(json.dumps(dados['json'], indent=2, ensure_ascii=False))

    print('\nContent-Type enviado:')
    print(dados['headers']['Content-Type'])


if __name__ == '__main__':
    exercicio_3()