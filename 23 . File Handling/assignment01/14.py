with open("mark.txt","r") as file:
    l=file.readlines()

with open("result.txt","w") as file:
    for i in l:
        name,mark=i.split()
        if int(mark)>=40:
            file.write(f"{name} Pass\n")
        else:
            file.write(f"{name} Fail\n")