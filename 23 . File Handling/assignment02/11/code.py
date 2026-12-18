import json,csv

data = []
with open('./students.csv','r',newline='') as file:
    a = csv.DictReader(file)
    for i in a:
        data.append(i)
with open('./students.json','w')as file:
    json.dump(data,file,indent=4)