with open("numbers.txt","r") as file:
    nums=[int(l) for l in file]

ev=[]
od=[]

for i in nums:
    if i%2:
        od.append(i)
    else:
        ev.append(i)

with open("even.txt","w") as file:
    for i in ev:
        file.write(f"{i}\n")

with open("odd.txt","w") as file:
    for i in od:
        file.write(f"{i}\n")