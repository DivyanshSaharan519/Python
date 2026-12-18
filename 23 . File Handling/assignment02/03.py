import csv

with open('./employees.csv','a',newline='') as file:
    w = csv.writer(file)
    w.writerow([103, "Amit"])