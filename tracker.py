import argparse,json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
DATA=Path(__file__).with_name('study_sessions.json')
def load():
 try:return json.loads(DATA.read_text(encoding='utf-8')) if DATA.exists() else []
 except (OSError,json.JSONDecodeError):print('Data file is unreadable.');return []
def add():
 subject=input('Subject: ').strip()
 if not subject:print('Subject cannot be empty.');return
 try:
  minutes=int(input('Duration in minutes: '))
  if minutes<=0:raise ValueError
 except ValueError:print('Enter a positive whole number.');return
 note=input('Note (optional): ').strip();rows=load();rows.append({'date':datetime.now().astimezone().isoformat(timespec='minutes'),'subject':subject,'minutes':minutes,'note':note});DATA.write_text(json.dumps(rows,indent=2),encoding='utf-8');print('Session saved.')
def listing():
 rows=load()
 if not rows:print('No sessions recorded.');return
 for i,r in enumerate(rows,1):print(f"{i}. {r.get('date','')} | {r.get('subject','')} | {r.get('minutes',0)} min")
def summary():
 totals=defaultdict(int)
 for r in load():totals[str(r.get('subject','Unknown'))]+=int(r.get('minutes',0))
 if not totals:print('No study time recorded.');return
 for s,m in sorted(totals.items(),key=lambda x:x[1],reverse=True):print(f'{s}: {m//60}h {m%60}m')
 print('Total:',sum(totals.values()),'minutes')
p=argparse.ArgumentParser(description='Track study sessions locally');p.add_argument('command',choices=['add','list','summary']);a=p.parse_args()
{'add':add,'list':listing,'summary':summary}[a.command]()
