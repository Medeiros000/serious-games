import copy

template_statement={
    "actor":{
        "id":None
    },
    "verb":{
        "id":"https://w3id.org/xapi/seriousgames/verbs/"
    },
    "object":{
        "id":None,
        "definition":{
            "type":"https://w3id.org/xapi/seriousgames/activity-types/"
        }
    },
    "timestamp":None
}

def generator(randomPlayer, randomVerb, randomType,randomID, time):
    statement = copy.deepcopy(template_statement)
    statement["actor"]["name"]=str(randomPlayer)
    statement["actor"]["id"]=str(randomPlayer)
    statement["verb"]["id"]+=randomVerb
    statement["object"]["definition"]["type"]+=randomType
    statement["object"]["id"]=str(randomID)
    statement["timestamp"]=time.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    return statement
