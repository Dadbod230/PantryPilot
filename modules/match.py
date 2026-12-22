import json
from pathlib import Path

def run(items,path):
    recipes=json.loads(Path(path).read_text(encoding='utf-8')); available=set(items); results=[]
    if not isinstance(recipes,list):raise ValueError('Recipes must be a JSON list')
    for r in recipes:
        if not isinstance(r,dict) or not isinstance(r.get('name'),str) or not isinstance(r.get('ingredients'),list) or not r['ingredients'] or any(not isinstance(x,str) or not x.strip() for x in r['ingredients']):raise ValueError('Each recipe needs a name and nonempty ingredient list')
        needed={x.strip().casefold() for x in r['ingredients']}; missing=needed-available
        results.append({'name':r['name'],'missing':sorted(missing),'match_percent':round(100*(len(needed)-len(missing))/len(needed))})
    return sorted(results,key=lambda r:(-r['match_percent'],r['name']))
