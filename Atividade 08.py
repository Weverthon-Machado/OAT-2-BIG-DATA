import time
import requests
import pandas as pd
from bs4 import BeautifulSoup

def exercicio_8():
    print("\n" + "="*50)
    print("EXERCÍCIO 8 — Paginação")
    print("="*50)
 
    def extrair_livros_pagina(pagina):
        url = f'https://books.toscrape.com/catalogue/page-{pagina}.html'
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
 
        livros = []
        for livro in soup.find_all('article', class_='product_pod'):
            titulo = livro.find('h3').find('a')['title']
            preco = float(livro.find(class_='price_color').text.replace('Â£', '').replace('£', ''))
            livros.append({'titulo': titulo, 'preco': preco, 'pagina': pagina})
        return livros
 
    todos_livros = []
    for p in range(1, 6):  # páginas 1 a 5
        print(f'Coletando página {p}...')
        todos_livros.extend(extrair_livros_pagina(p))
        time.sleep(0.5)  # boa prática: respeitar o servidor
 
    df_all = pd.DataFrame(todos_livros)
    print(f'\nTotal coletado: {len(df_all)} livros')
 
    media_por_pagina = df_all.groupby('pagina')['preco'].mean().round(2)
    print('\nPreço médio por página:')
    print(media_por_pagina)

if __name__ == '__main__':
    exercicio_8()