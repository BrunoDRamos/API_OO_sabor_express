
import json
import requests #


url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

response = requests.get(url)


if response.status_code == 200:
    dados_json = response.json()

    dados_restaurante: dict = {}
    for restaurante in dados_json:
        nome_restaurante = restaurante['Company']
        if nome_restaurante not in dados_restaurante:
            dados_restaurante[nome_restaurante] = []

        dados_restaurante[nome_restaurante].append({
            'item': restaurante['Item'],
            'price': restaurante['price'],
            'description': restaurante['description']
        })
else:
    print(f'Erro ao acessar a API: {response.status_code}')


for nome_restaurante, dados in dados_restaurante.items():
    nome_arquivo = f'dados/{nome_restaurante}.json'

    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo_restaurante:
        json.dump(dados, arquivo_restaurante, ensure_ascii=False, indent=4)