with open("story.txt","r") as file:
    ws=file.read().split()
    print(len(ws))