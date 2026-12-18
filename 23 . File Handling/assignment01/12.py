with open("raw.txt","r") as file:
    l=file.readlines()

with open("clean.txt","w") as file:
    for i in l:
        if i.strip():file.write(i)