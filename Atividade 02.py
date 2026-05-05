import requests

def exercicio_2():
    print("\n" + "="*50)
    print("EXERCÍCIO 2 — Tratamento de erros")
    print("="*50)
 
    def buscar_url(url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # lança HTTPError se status >= 400
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f'Erro HTTP: {e}')
            return None
        except requests.exceptions.ConnectionError:
            print('Erro: sem conexão com a internet')
            return None
 
    # Teste 1 — URL válida
    print('--- URL válida ---')
    resultado = buscar_url('https://httpbin.org/get')
    print(type(resultado))
 
    # Teste 2 — URL com erro 404
    print('\n--- URL com erro 404 ---')
    resultado = buscar_url('https://httpbin.org/status/404')
    print(resultado)
    
