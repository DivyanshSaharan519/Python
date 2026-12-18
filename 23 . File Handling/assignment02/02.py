import csv

products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
with open('./products.csv','w',newline='') as file:
    w = csv.writer(file)
    w.writerow(["name","price"])
    w.writerows(products)