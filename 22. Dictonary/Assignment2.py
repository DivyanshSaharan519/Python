# Q1
students = {
    "name":"praveen",
    "roll_no":24,
    "course":"cse",
    "city":"nagaur"
}
print(students.keys())
print(students.values())

# Q2
countries = {
    "India": "New Delhi",
    "USA": "Washington, D.C.",
    "France": "Paris",
    "Japan": "Tokyo",
    "Germany": "Berlin"
}
for country, capital in countries.items():
    print("The capital of " + country + " is " + capital)

# Q3
book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
print(book.get("title"))
print(book.get("author"))
print(book.get("price"))
print(book.get("publisher","Not Available"))

# Q4
cart = {
    "Laptop": 1,
    "Mouse": 2,
    "Keyboard": 1,
    "Headphones": 3
}
print("Shopping Cart:", cart)
cart.clear()
print("After clearing:", cart)

# Q5
marks = {
    "Python": 85,
    "JavaScript": 90,
    "Mathematics": 88,
    "English": 78,
    "Computer Science": 95
}
total=sum(marks.values())
h=max(marks.values())
l=min(marks.values())
print("Total:",total)
print("Average:",total/len(marks))
print("Highest:",h)
print("Lowest:",l)

# Q6
products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Keyboard": 1500,
    "Mouse": 800,
    "Headphones": 2500
}
product_name = input("Enter product name:")
price = products.get(product_name,"Product not found")
print(price)

# Q7
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
fruit_name = input("Enter fruit name: ")
if fruit_name in fruits.keys():
    print("Fruit found")
else:
    print("Fruit not found")
price = int(input("Enter fruit price: "))
if price in fruits.values():
    print("Price found")
else:
    print("Price not found")

# Q8
employees = {
    "employee1":50000,
    "employee2":45000,
    "employee3":38000,
    "employee4":58000,
    "employee5":30000,
}
count=0
for employee,salary in employees.items():
    if salary>=40000:
        print(employee,":",salary)
        count+=1
print(str(count) + " employees earning more than ₹40,000")

# Q9
numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
print("Keys with even values:")
for key, value in numbers.items():
    if value % 2 == 0:
        print(key)
print("Keys with odd values:")
for key, value in numbers.items():
    if value % 2 != 0:
        print(key)

# Q10
price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
total_revenue = 0
for product in price:
    revenue = price[product] * quantity_sold[product]
    print(product, "Revenue:", revenue)
    total_revenue += revenue
print("Total Revenue:", total_revenue)