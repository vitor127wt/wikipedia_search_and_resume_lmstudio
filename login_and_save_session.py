import requests
from pathlib import Path
from create_login_json import create_login_file
from get_get_credentials_from_user import get_credentials_from_user
from get_login_token import gerar_token_login
import json


END_POINT = 'https://www.mediawiki.org/w/api.php'


def login():
    SESSION = gerar_token_login()
    credentials_path = Path('BOT_LOGIN.json')

    with open(credentials_path, 'r', encoding='utf-8') as f:
        credentials = json.load(f)
        f.close()

    if credentials['LOGIN'] is None:
        get_credentials_from_user()

    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'
    }
    PARAMETROS = {
        'action': "login",
        'lgname': credentials['LOGIN'],
        'lgpassword': credentials['PASSWORD'],
        'lgtoken': credentials['TOKEN'],
        'format': "json"
    }

    response = SESSION.post(END_POINT, data=PARAMETROS, headers=HEADERS)
    success = response.json()
    SESSION_COOKIES = SESSION.cookies.get_dict()
    with open('session_cookies.json', 'w', encoding='utf-8') as f:
        json.dump(SESSION_COOKIES, f, ensure_ascii=False, indent=4)
        f.close()
    if success['login']['result'] == 'Success':
        return SESSION
    raise requests.exceptions.Any('Falha no Login')
