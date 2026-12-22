from modules import inventory,match,plan
from ui import launch
from pathlib import Path

def gui():
    def items(d):return inventory.run(d['inv'])
    def matches(d):return match.run(items(d),d['recipes'] if d['recipes'] != 'Default Recipe Library' else Path(__file__).with_name('recipes.json'))
    def meals(d):return plan.run(matches(d),d['count'])
    return launch('PantryPilot','Make the most of what you already have.','#31594A',[('inv','Inventory JSON','file',''),('new','New ingredients (CSV)','text',''),('recipes','Recipe JSON','file','Default Recipe Library'),('count','Number of meals','text','3'),('out','New meal plan JSON','save','')],[('Inventory',lambda d:inventory.save(d['inv'],d['new'].split(',')) if d['new'] else items(d)),('Match recipes',matches),('Plan meals',meals),('Export plan',lambda d:plan.save(meals(d),d['out']))])
if __name__=='__main__':gui().mainloop()
