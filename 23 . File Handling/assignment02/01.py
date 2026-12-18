import csv

with open('./students.csv','r',newline='') as file:
    d = csv.DictReader(file)
    for i in d:
        print(i['name']+': '+i['marks'])