from datetime import datetime
import json
import os

from generator.saveData.selectFileWidget import FileBrowser

global filebrowser
filebrowser = FileBrowser()

def save_generated_data(statement_dict, verbs, types):
    start_time = datetime.now()
    strtime=start_time.strftime("%Y-%m-%d-%H-%M-%S")
    filename="generated_"
    for v in verbs:
        filename+=v+"_"
    for t in types:
        filename+=t+"_"
    filename+=str(len(statement_dict))+"statements_"+strtime+".json"
    path=os.path.join(filebrowser.path,filename)
    with open(path, 'w', encoding='UTF-8') as file:
        file.write(json.dumps(statement_dict, indent=2))
    end_time = datetime.now()
