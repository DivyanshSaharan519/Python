import csv

total = c = 0
with open('./marks.csv','r',newline='') as file:
    marks = csv.DictReader(file)
    for i in marks:
        total+=int(i['marks'])
        c+=1
print(f"""Total: {total}
Average: {total/c:.2f}""")