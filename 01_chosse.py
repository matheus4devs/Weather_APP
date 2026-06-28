import requests
import pprint # biblioteca pprint ela tem uma funcao pprint.pprint que deixa a print mais separado melhor de navegar

api_key = "2e034304a5aa4c9986f201743262806"
link_api = "http://api.weatherapi.com/v1/current.json"

cidade = input("Digite a cidade desejada: ")



parametros = {
    "key": api_key, #chave da api
    "q": f"{cidade}", #parametro da localizacao da pesquisa de clima
    "lang": "pt" #parametro de lingua personalizada da API
}

resposta = requests.get(link_api, params=parametros) #params= puxa os parametros

if resposta.status_code == 200:
    dados_requisicao = resposta.json()
    cidade = dados_requisicao['location']['name']
    temp = dados_requisicao['current']['temp_c']
    descricao = dados_requisicao['current']['condition']['text']
    pais = dados_requisicao['location']['country']
    horario = dados_requisicao['location']['localtime']

    print(f"Cidade: {cidade}\nPais: {pais}\nTemperatura: {temp}\nDescricao do tempo: {descricao}\nData/Hora: {horario}")
else:
    print(f'ERRO: {resposta.status_code}')