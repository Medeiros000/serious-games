import random

def checkType(checkType, randomID, randomPlayer, types):
    randomType=None
    for type in checkType.keys():
            if randomID in checkType[type].keys():
                randomType=type
    if randomType==None:
            randomType=random.choice(types)
            if randomType not in checkType.keys():
                checkType[randomType]={}
            checkType[randomType][randomID]={}
    if randomPlayer not in checkType[randomType][randomID].keys():
            checkType[randomType][randomID][randomPlayer]=None
    return randomType
