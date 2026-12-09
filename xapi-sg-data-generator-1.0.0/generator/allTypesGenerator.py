from datetime import datetime
import random
import ipywidgets as widgets
from ipywidgets import Layout
from IPython.display import clear_output

from generator.AccessibleGenerator import generate_accessibles
from generator.AlternativeGenerator import generate_alternatives
from generator.CompletableGenerator import generate_completable
from generator.GameObjectsGenerator import generate_GameObjects
from generator.IDsPlayerTimeGenerator import generate_times_datas
from generator.saveData.saveFunctions import save_generated_data
from generator.ui_output import output

tems_layout = widgets.Layout( width='auto') # override the default width of the button to 'auto' to let the button grow

box_layout = Layout(display='flex',
                    flex_flow='column',
                    align_items='stretch',
                    border='solid',
                    width='50%')

def generateAllTypes(change):
    with output:
        print("Starting the data generation")
    start_time=datetime.now()
    accessibleStatements = generate_accessibles()
    indexAccessible = 0
    alternativeStatements = generate_alternatives()
    indexAlternative = 0
    completableStatements = generate_completable()
    indexCompletable = 0
    gameObjectsStatements = generate_GameObjects()
    indexGameObjects = 0
    nbTotalTrace = len(accessibleStatements)\
                 +len(alternativeStatements)\
                 +len(completableStatements)\
                 +len(gameObjectsStatements)
    listType=["accessible","alternative","completable","gameObjects"]
    times=generate_times_datas(nbTotalTrace)
    allTypesStatements=[]
    for i in range(nbTotalTrace):
        randomType=random.choice(listType)
        if randomType=="accessible":
            statement=accessibleStatements[indexAccessible]
            indexAccessible+=1
            if indexAccessible==len(accessibleStatements):
                listType.remove("accessible")
        if randomType=="alternative":
            statement=alternativeStatements[indexAlternative]
            indexAlternative+=1
            if indexAlternative==len(alternativeStatements):
                listType.remove("alternative")
        if randomType=="completable":
            statement=completableStatements[indexCompletable]
            indexCompletable+=1
            if indexCompletable==len(completableStatements):
                listType.remove("completable")
        if randomType=="gameObjects":
            statement=gameObjectsStatements[indexGameObjects]
            indexGameObjects+=1
            if indexGameObjects==len(gameObjectsStatements):
                listType.remove("gameObjects")
        statement["timestamp"]=times[i].strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        allTypesStatements.append(statement)
    save_generated_data(allTypesStatements, [], ["accessible","alternative","completable","gameObjects"])
    end_time=datetime.now()
    delta=end_time-start_time
    with output:
        print("End the data generation")
        print("Generated in "+str(delta))
        clear_output(wait=True)

global buttonGenerateAllTypes
buttonGenerateAllTypes=widgets.Button(description='Generate Data', layout=widgets.Layout(width='auto'))
buttonGenerateAllTypes.on_click(generateAllTypes)
