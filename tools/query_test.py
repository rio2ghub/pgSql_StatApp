import os, sys
proj_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if proj_root not in sys.path:
    sys.path.insert(0, proj_root)

from app.database.connection import engine
from sqlalchemy import text

with engine.connect() as conn:
    def try_q(q):
        try:
            with engine.connect() as c:
                r = c.execute(text(q)).all()
                print(q, '->', r)
        except Exception as e:
            print(q, 'ERROR ->', repr(e))

    try_q('SELECT id, name FROM teams LIMIT 5')
    try_q('SELECT id, name FROM players LIMIT 5')
    try_q('SELECT id, home_team_id, away_team_id FROM matches LIMIT 5')
    try_q('SELECT * FROM eu_football_performance LIMIT 5')
