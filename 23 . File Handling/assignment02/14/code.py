import json,csv

data = []
with open('./results.json','r')as file:
    a = json.load(file)
    data.append(['name','total','average','result'])
    for i in a:
        data.append([i['name'],f'{sum(i["marks"].values())}',f'{sum(i["marks"].values())/2:.2f}',("Fail" if any(mark < 40 for mark in i["marks"].values()) else "Pass")])
with open('./report.csv','w',newline='') as file:
    w = csv.writer(file)
    w.writerows(data)