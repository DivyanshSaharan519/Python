import json,csv

data = {
    "products" :  {},
    "total_revenue" : 0
}
with open('./products.json','r') as file:
    a = json.load(file)
    for i,j in a.items():
        data['products'][i]={"name": j['name'], "quantity_sold": 0, "revenue": j['price']}

with open('./sales.csv','r') as file:
    b = csv.DictReader(file)
    for i in b:
        data['products'][i['product_id']]["quantity_sold"]+=int(i['quantity'])
    for i in data['products']:
        data['products'][i]["revenue"]*=data['products'][i]["quantity_sold"]
        data['total_revenue']+=data['products'][i]["revenue"]

with open('./sales_report.json','w') as file:
    json.dump(data,file,indent=4)
