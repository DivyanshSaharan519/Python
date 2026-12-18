msg=input("Enter message: ")

with open("diary.txt",'a+') as file:
    file.seek(0)
    if file.read() == "":
        file.write(f"{msg}\n")
    else:
        file.seek(0)
        if repr(file.read()).endswith(r"\n"):
            file.write(f"{msg}\n")
        else:
            file.write(f"\n{msg}\n")