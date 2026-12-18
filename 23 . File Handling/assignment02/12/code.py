import json,csv

data = []
flag = True
with open('./employees.json','r')as file:
    a = json.load(file)
    for i in a:
        if flag:
            flag=False
            data.append(i.keys())
        data.append(i.values())
with open('./employees.csv','w',newline='') as file:
    w = csv.writer(file)
    w.writerows(data)