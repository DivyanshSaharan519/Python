import csv

pas = []
with open('./students.csv','r',newline='') as file:
    d = csv.DictReader(file)
    for i in d:
        if int(i['marks']) >= 40:
            pas.append([i['name'],i['marks']])    
with open('./passed.csv','w',newline='') as file:
    w = csv.writer(file)
    w.writerow(["name","mark"])
    w.writerows(pas)