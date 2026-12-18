import csv

with open('./products.csv','r',newline='') as file:
    w = csv.DictReader(file)
    for i in w:
        if i['name']=='Notebook':
            print(i['name']+": "+i['price'])