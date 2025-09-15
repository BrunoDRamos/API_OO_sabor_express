import requests

from fastapi import FastAPI, Query


app = FastAPI()

@app.get('/api/hello')
def hello_world():
    '''
    Endpoint que exibe a mensagem Hello, World!
    '''
    return {'message': 'Hello, World!'}


@app.get('/api/restaurantes/')
def get_restaurants(restaurante: str = Query(None)):
    '''
    Endpoint para retornar o cardápio dos restaurantes.
    '''

    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {'dados': dados_json}

        dados_restaurante = []
        for item in dados_json:
            if item['Company'] == restaurante:
                dados_restaurante.append({
                    'item': item['Item'],
                    'price': item['price'],
                    'description': item['description']
                })
        return {'restaurante': restaurante, 'cardápio': dados_restaurante}

    else:
        return {'Erro': f'{response.status_code} - {response.text}'}
