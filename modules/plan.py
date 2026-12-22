import json

def run(matches,count):
    count=int(count)
    if not 1<=count<=31:raise ValueError('Choose 1–31 meals')
    chosen=matches[:count]
    return {'meals':[r['name'] for r in chosen],'shopping_list':sorted({x for r in chosen for x in r['missing']}),'note':'Ingredient presence only; check quantities, allergies and food safety.'}
def save(plan,path):
    with open(path,'x',encoding='utf-8') as f:json.dump(plan,f,indent=2)
    return plan
