import json,csv

data = {}
with open('./employees.csv','r',newline='') as file:
    a = csv.DictReader(file)
    for i in a:
        if i['department'] not in data:data[i['department']]={"count": 1, "total_salary": int(i['salary'])}
        else:
            data[i['department']]["count"]+=1
            data[i['department']]["total_salary"]+=int(i['salary'])
with open('./summary.json','w')as file:
    json.dump(data,file,indent=4)