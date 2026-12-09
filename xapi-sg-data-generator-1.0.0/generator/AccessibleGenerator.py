from datetime import datetime
import random
import ipywidgets as widgets
from ipywidgets import HBox, VBox
from IPython.display import clear_output

from generator.IDsPlayerTimeGenerator import generate_IDs, generate_players, generate_times_datas
from generator.TypeChecker import checkType
from generator.multipleSelectorCheckboxesWidget import GeneratorMultiCheckboxWidget
from generator.saveData.saveFunctions import save_generated_data
from generator.statementGenerator import generator
from generator.ui_output import output

nbtracesAccessible = widgets.IntSlider(description="Traces", min=0, value=1, max=10000, continuous_update=False)
nbtracesAccessibletext = widgets.IntText(description="", continuous_update=False)
widgets.link((nbtracesAccessible, 'value'), (nbtracesAccessibletext, 'value'))
tracesAccessible=VBox([nbtracesAccessible,nbtracesAccessibletext])

nbplayersAccessible = widgets.IntSlider(description="Players", min=0, value=1, continuous_update=False)
nbplayersAccessibletext = widgets.IntText(description="", continuous_update=False)
widgets.link((nbplayersAccessible, 'value'), (nbplayersAccessibletext, 'value'))
widgets.link((nbtracesAccessible, 'value'), (nbplayersAccessible, 'max'))
playersAccessible=VBox([nbplayersAccessible,nbplayersAccessibletext])

nbIDsAccessible = widgets.IntSlider(description="IDs", min=0, value=1, continuous_update=False)
nbIDsAccessibletext = widgets.IntText(description="", continuous_update=False)
widgets.link((nbIDsAccessible, 'value'), (nbIDsAccessibletext, 'value'))
widgets.link((nbtracesAccessible, 'value'),(nbIDsAccessible, 'max'))
IDsAccessible=VBox([nbIDsAccessible,nbIDsAccessibletext])

vbox_nb_traces_ID_player_accessible=VBox([tracesAccessible,playersAccessible, IDsAccessible])

verbs_accessibles=["accessed", "skipped"]
checkboxes_verbs_accessibles=GeneratorMultiCheckboxWidget("Accessibles verbs", verbs_accessibles)

types_accessibles=["screen", "area", "zone", "cutscene", "accessible"]
checkboxes_types_accessibles=GeneratorMultiCheckboxWidget("Accessibles types", types_accessibles)

def generate_accessibles(change=None):
    start_time=datetime.now()
    if change!=None:
        with output:
            print("Starting the data generation")
    verbs=checkboxes_verbs_accessibles.get_selected_options()
    types=checkboxes_types_accessibles.get_selected_options()
    ids=generate_IDs(nbIDsAccessible.value)
    times=generate_times_datas(nbtracesAccessible.value)
    player=generate_players(nbplayersAccessible.value)
    statements=[]
    checkTypes={}
    for i in range(nbtracesAccessible.value):
        randomID=random.choice(ids)
        randomPlayer=random.choice(player)
        randomType = checkType(checkTypes,randomID,randomPlayer,types)
        if checkTypes[randomType][randomID][randomPlayer]==None:
            randomVerb="accessed"
            checkTypes[randomType][randomID][randomPlayer]=True
        else:
            randomVerb="skipped"
            checkTypes[randomType][randomID][randomPlayer]=None
        time=times[i]
        statement=generator(randomPlayer, randomVerb, randomType,randomID, time)
        statements.append(statement)
    if change==None:
        return statements
    else:
        save_generated_data(statements, verbs, types)
        end_time=datetime.now()
        delta=end_time-start_time
        with output:
            print("End the data generation")
            print("Generated in "+str(delta))
            clear_output(wait=True)

buttonAccessible=widgets.Button(description='Generate Accessible Data', layout = widgets.Layout( width='auto'))
buttonAccessible.on_click(generate_accessibles)

global tabAccessible
tabAccessible=VBox([
    HBox([
        checkboxes_verbs_accessibles.multi_select,
        checkboxes_types_accessibles.multi_select,
        vbox_nb_traces_ID_player_accessible
    ]),
    buttonAccessible
])
