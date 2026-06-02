from pathlib import Path
import json


def create_login_file():
    bot_login_path = Path('BOT_LOGIN.json')
    if not bot_login_path.exists():
        bot_login_path.touch()
        with open(bot_login_path, 'w', encoding='utf-8') as f:
            bot_login_data = {}
            bot_login_data['LOGIN'] = None
            bot_login_data['PASSWORD'] = None
            bot_login_data['TOKEN'] = None
            json.dump(bot_login_data, f, indent=4, ensure_ascii=False)
            f.close
        return True
    return False
