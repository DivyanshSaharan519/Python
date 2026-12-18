w=input("Enter word to search: ").lower()

with open("message.txt","r") as file:
    ws=file.read().lower().split()

print(ws.count(w))