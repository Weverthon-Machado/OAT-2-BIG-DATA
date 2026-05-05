import requests


def exercicio_1():
    print("\n" + "="*50)
    print("EXERCÍCIO 1 — Requisição GET básica")
    print("="*50)

    url = 'https://httpbin.org/get'

    response = requests.get(url)
    print(f'Status code: {response.status_code}')

    dados = response.json()
    print(f'Meu IP público: {dados["origin"]}')

# ← adicione isso aqui no final
if __name__ == '__main__':
    exercicio_1()