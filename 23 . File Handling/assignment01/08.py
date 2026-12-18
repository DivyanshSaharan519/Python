with open("marks.txt","r") as file:
    marks=[int(line) for line in file]

if marks:
    total=sum(marks)
    average=total/len(marks)
    print(f"Total: {total}")
    print(f"Average: {average}")
else:
    print("No marks available")