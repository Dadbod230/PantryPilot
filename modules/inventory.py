import json
from pathlib import Path

def run(path):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data,list) or any(not isinstance(x,str) or not x.strip() for x in data):raise ValueError('Inventory must be a JSON list of ingredient names')
    return sorted({x.strip().casefold() for x in data})
def save(path,items):
    with open(path,'x',encoding='utf-8') as f:json.dump(sorted({x.strip().casefold() for x in items if x.strip()}),f,indent=2)
    return run(path)
