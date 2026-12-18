with open("source.txt","r") as file:
    s=file.read()

with open("destination.txt","w") as file:
    file.write(s)