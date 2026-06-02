from pathlib import Path
import json


def get_credentials_from_user():
    print(f'\n Obtenha credenciais de login em https://www.mediawiki.org/wiki/Special:BotPasswords')
    user = input('User: ')
    password = input('Password: ')
    bot_login_path = Path('BOT_LOGIN.json')
    with open(bot_login_path, 'r', encoding='utf-8') as f:
        bot_login_data = json.load(f)
        f.close
    bot_login_data['LOGIN'] = user
    bot_login_data['PASSWORD'] = password
    with open(bot_login_path, 'w', encoding='utf-8') as f:
        json.dump(bot_login_data, f, ensure_ascii=False, indent=4)
        f.close
