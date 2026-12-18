import json

ans = []
with open('./inventory.json','r+') as file:
    o = json.load(file)
    for i in o:
        if i['id']==102:i['quantity']=15
    file.seek(0)
    json.dump(o,file,indent=4)