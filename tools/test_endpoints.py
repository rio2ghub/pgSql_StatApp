import requests
import sys

endpoints = [
    'http://127.0.0.1:8000/api/players',
    'http://127.0.0.1:8000/api/teams',
    'http://127.0.0.1:8000/api/matches',
    'http://127.0.0.1:8000/stats/league_table',
    'http://127.0.0.1:8000/stats/player_form',
    'http://127.0.0.1:8000/api/data'
]

for e in endpoints:
    try:
        r = requests.get(e, timeout=10)
        print('ENDPOINT:', e)
        print('STATUS:', r.status_code)
        text = r.text
        if len(text) > 2000:
            print(text[:2000])
            print('... (truncated)')
        else:
            print(text)
        print('\n' + ('-'*60) + '\n')
    except Exception as ex:
        print('ENDPOINT:', e)
        print('ERROR:', ex)
        print('\n' + ('-'*60) + '\n')
        sys.exit(1)
