import requests

SESSAO = requests.Session()
END_POINT = 'https://www.mediawiki.org/w/api.php'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'
}
PARAMETROS_GET_LOGIN_TOKEN = {
    'action': "query",
    'meta': "tokens",
    'type': "login",
    'format': "json"
}

response = SESSAO.get(
    END_POINT, params=PARAMETROS_GET_LOGIN_TOKEN, headers=HEADERS)

dados = response.json()

with open('json_login_token.json', 'w', encoding='utf-8') as f:
    f.write(response.text)
    f.close()

TOKEN = dados['query']['tokens']['logintoken']

print(TOKEN)
