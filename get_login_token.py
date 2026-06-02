import requests
from pathlib import Path
import json
from create_login_json import create_login_file


def gerar_token_login() -> str:
    SESSION = requests.Session()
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

    response = SESSION.get(
        END_POINT, params=PARAMETROS_GET_LOGIN_TOKEN, headers=HEADERS)

    dados = response.json()

    TOKEN = dados['query']['tokens']['logintoken']

    bot_login_path = Path('BOT_LOGIN.json')

    if not bot_login_path.exists():
        create_login_file()
    with open(bot_login_path, 'r', encoding='utf-8') as f:
        bot_login_data = json.load(f)
        bot_login_data['TOKEN'] = TOKEN
        f.close()
    with open(bot_login_path, 'w', encoding='utf-8') as f:
        json.dump(bot_login_data, f, indent=4, ensure_ascii=False)
        f.close()
    return SESSION
