import json

stds = []
h = 0
with open('./students.json','r') as file:
    o = json.load(file)
    for i in o:
        if i['marks']>h:
            stds = []
            h = i['marks']
            stds.append(i)
        elif i['marks']==h:
            stds.append(i)
for i in stds:
    print(f'{i['name']}: {i['marks']}')