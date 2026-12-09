from datetime import datetime, timedelta
import random
import uuid

def generate_players(nbPlayer):
    tabplayers=[]
    for n in range(0, nbPlayer):
        tabplayers.append(uuid.uuid4())
    return tabplayers

def generate_IDs(nbID):
    tabIDs=[]
    for n in range(0, nbID):
        tabIDs.append(uuid.uuid4())
    return tabIDs

def generate_times_datas(nbTrace):
    times=[]
    time = datetime.now()
    for n in range(0, nbTrace):
        times.append(time)
        timeToSleep = random.random()*100
        dtime=timedelta(seconds=timeToSleep)
        time+=dtime
    return times
