import requests
import time
import json

url = "https://steamcommunity.com/market/search/render/"
headers = {'User-Agent': 'Mozilla/5.0'} # Evita alguns bloqueios simples

params = {
    "query": "",
    "start": 0, # Onde começa
    "count": 10, # Quantos itens por "página" (Máximo é 10)
    "search_descriptions": 0,
    "sort_column": "price",
    "sort_dir": "asc",
    "appid": 730,
    "category_730_ItemSet[]":"tag_set_weapons_ii",
    "category_730_Exterior[]":"",#"tag_WearCategory0",
    "norender": 1 #pega apenas os dados, não pega o visual da HTML
}


inicio = 0
passo = 10 # Tem que ser igual ao 'count'


todos_itens = []
total_itens_no_mercado = 9999

while len(todos_itens) < total_itens_no_mercado:
    params['start'] = inicio
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code != 200:
        print(f"Erro {response.status_code}. Provável bloqueio da Steam. Esperando um pouco...")
        time.sleep(60) # Se der erro, espera 1 minuto
        continue

    data = response.json()
    
    # Pega a lista de itens dessa página
    resultados_atuais = data.get('results', [])
    
    if not resultados_atuais:
        break # Para o loop se não vier mais nada
    
    todos_itens.extend(resultados_atuais)
    
    # Pega o total de itens que existem na busca (informado pela Steam)
    total_itens_no_mercado = data.get('total_count', 0)
    
    print(f"Progresso: {len(todos_itens)} / {total_itens_no_mercado}")
    
    # Atualiza o próximo ponto de partida
    inicio += passo
    
    # RESPEITE O LIMITE: A Steam é sensível. 
    # Menos de 10-15 segundos entre requests pode causar banimento de IP temporário.
    if len(todos_itens) == total_itens_no_mercado: #somente requisições da página que tiver menos que 10 itens totais
        break
    else:
        time.sleep(15) 

print(f"Concluído! Total coletado: {len(todos_itens)}")

with open('itens_cs.json', 'w', encoding='utf-8') as f:
    json.dump(todos_itens, f)