# Q1
person = dict(name="praveen",age=18)
print(person)

# Q2
data = {'name': 'Ravi', 'city': 'Pune'}
print(data["city"])
print(data.get("city"))

# Q3
items = {'item': 'pen', 'price': 10}
items["price"]=15
print(items)

# Q4
student = {"name":"Mina"}
student.update({"course": "Python"})
print(student)

# Q5
colors = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
del colors["green"]
print(colors)

# Q6
marks = {'Math': 90, 'Science': 85, 'English': 88}
for key, value in marks.items():
    print(key, value)

# Q7
data = {
    'name': 'Arun',
    'age': 20
}
print(data.get("city", "Unknown"))

# Q8
d = {'book': 120, 'pen': 15, 'bag': 500}
total = 0
for values in d.values():
    total+=values
print(total)

# Q9
x={'a': 1, 'b': 2}
y={'b': 5, 'c': 3}
x.update(y)
print(x)

# Q10
words = "apple pear apple mango pear apple".split()
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print(word_count)

# Q11
data = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
h = 0
topper = ""
for key,values in data.items():
    if values>h:
        h=values
        topper=key
print(topper,h)

# Q12
students = {
    'Asha': {'Math': 90, 'Science': 85},
    'Ravi': {'Math': 78, 'Science': 92}
}
print(students["Ravi"]["Science"])

# Q13
students = {'Asha': 101,'Ravi': 102,'Mina': 103}
new_dict = {}
for name, id in students.items():
    new_dict[id] = name
print(new_dict)

# Q14
products = {'tea': 40,'coffee': 80,'juice': 60,'water': 20}
minimum = 60
for name, price in sorted(products.items()):
    if price >= minimum:
        print(name)

# Q15
departments = {'Sales': ['Asha', 'Ravi'],'Tech': ['Mina', 'Ravi']}
employees = {}
for department, names in departments.items():
    for name in names:
        if name not in employees:
            employees[name] = []
        employees[name].append(department)
for name in sorted(employees):
    print(f"{name}: {', '.join(sorted(employees[name]))}")