import json

server = {

    "hostname":"web01",

    "cpu":45,

    "memory":60
}

print(json.dumps(server,indent=4))
