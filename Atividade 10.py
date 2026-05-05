import requests
import json
from bs4 import BeautifulSoup
from datetime import datetime

def exercicio_10():
    print("\n" + "="*50)
    print("EXERCÍCIO 10 — Pipeline completo")
    print("="*50)
 
    # Fonte 1: Cotação do dólar
    def obter_cotacao_dolar():
        try:
            url = 'https://economia.awesomeapi.com.br/last/USD-BRL'
            dados = requests.get(url, timeout=10).json()
            return {
                'valor':    float(dados['USDBRL']['bid']),
                'variacao': float(dados['USDBRL']['varBid'])
            }
        except Exception as e:
            print(f'  Cotação indisponível: {e}')
            return None
 
    # Fonte 2: Endereço por CEP
    def obter_endereco(cep):
        try:
            url = f'https://viacep.com.br/ws/{cep}/json/'
            dados = requests.get(url, timeout=10).json()
            return f"{dados['logradouro']}, {dados['bairro']}, {dados['localidade']}-{dados['uf']}"
        except Exception as e:
            print(f'  CEP indisponível: {e}')
            return None
 
    # Fonte 3: Top 5 livros mais baratos
    def obter_top_livros(n=5):
        try:
            url = 'https://books.toscrape.com/'
            r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=15)
            soup = BeautifulSoup(r.text, 'html.parser')
            livros = []
            for livro in soup.find_all('article', class_='product_pod'):
                titulo = livro.find('h3').find('a')['title']
                preco = float(livro.find(class_='price_color').text.replace('Â£', '').replace('£', ''))
                livros.append({'titulo': titulo, 'preco_gbp': preco})
            return sorted(livros, key=lambda x: x['preco_gbp'])[:n]
        except Exception as e:
            print(f'  Livros indisponíveis: {e}')
            return []
 
    print(' Gerando relatório...\n')
 
    relatorio = {
        'gerado_em':   datetime.now().strftime('%d/%m/%Y %H:%M'),
        'cotacao_usd': obter_cotacao_dolar(),
        'filial':      obter_endereco('70040-020'),  # Brasília
        'top_livros':  obter_top_livros(5)
    }
 
    print('=' * 50)
    print(f' RELATÓRIO — {relatorio["gerado_em"]}')
    print('=' * 50)
 
    if relatorio['cotacao_usd']:
        c = relatorio['cotacao_usd']
        print(f' Dólar: R$ {c["valor"]:.4f}  ({c["variacao"]:+.4f})')
 
    if relatorio['filial']:
        print(f' Filial: {relatorio["filial"]}')
 
    print('\n Top 5 livros mais baratos:')
    for i, livro in enumerate(relatorio['top_livros'], 1):
        print(f'  {i}. {livro["titulo"]} — £{livro["preco_gbp"]:.2f}')
 
    # Salva o relatório em JSON
    with open('relatorio.json', 'w', encoding='utf-8') as f:
        json.dump(relatorio, f, ensure_ascii=False, indent=2)
 
    print('\n Relatório salvo em relatorio.json')

if __name__ == '__main__':
    exercicio_10()