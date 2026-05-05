import requests
import pandas as pd
from bs4 import BeautifulSoup

def exercicio_7():
    print("\n" + "="*50)
    print("EXERCÍCIO 7 — Web Scraping com BeautifulSoup")
    print("="*50)
 
    url = 'https://books.toscrape.com/'
    headers = {'User-Agent': 'Mozilla/5.0'}
 
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
 
    soup = BeautifulSoup(response.text, 'html.parser')
 
    livros = soup.find_all('article', class_='product_pod')
    print(f'Total de livros na página: {len(livros)}')
 
    registros = []
    for livro in livros:
        titulo = livro.find('h3').find('a')['title']
        preco_txt = livro.find(class_='price_color').text
        preco = float(preco_txt.replace('Â£', '').replace('£', ''))
        registros.append({'titulo': titulo, 'preco': preco})
 
    df_livros = pd.DataFrame(registros).sort_values('preco')
    print(df_livros.head(10).to_string(index=False))
 
    mais_barato = df_livros.iloc[0]
    print(f'\nLivro mais barato: "{mais_barato["titulo"]}" — £{mais_barato["preco"]:.2f}')

if __name__ == '__main__':
    exercicio_7()    