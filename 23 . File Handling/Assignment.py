# # Q1
# file = open("students1.txt","w",encoding="utf-8")
# file.write("Rahul")
# file.close()

# # Q2
# file = open("./message.txt","r",encoding="utf-8")
# print(file.read())
# file.close()

# # Q3
# file = open("./subjects.txt","r",encoding="utf-8")
# for i in range(2):
#     line = file.readline()
#     print(line, end="")
# file.close()

# # Q4
# file = open("./colors.txt","r",encoding="utf-8")
# print(file.readlines())
# file.close()

# # Q5
# file = open("./students5.txt","a",encoding="utf-8")
# file.write("Amit")
# file.close()

# # Q6
# with open("./notes.txt","r",encoding="utf-8") as file:
#     lines = file.readlines()
#     print(len(lines))

# # Q7
# with open("./story.txt","r",encoding="utf-8") as file:
#     words = file.read().split()
#     print(len(words))

# # Q8
# with open("./marks.txt","r",encoding="utf-8") as file:
#     l = file.read().split()
#     total=0
#     for i in l:
#         total+=int(i)
#     print("Total:",total)
#     print("Average:",total/len(l))

# # Q9
# with open("./source.txt", "r",encoding="utf-8") as source:
#     content = source.read()
# with open("./destination.txt", "w",encoding="utf-8") as destination:
#     destination.write(content)

# # Q10
# with open("./project/marks.txt","r",encoding="utf-8") as file:
#     print(file.read())

# # Q11
# with open("./numbers.txt","r",encoding="utf-8") as file:
#     nums = file.read().split()
#     for i in nums:
#         if int(i)%2==0:
#             with open("./even.txt","a",encoding="utf-8") as even:
#                 even.write(i + "\n")
#         else:
#             with open("./odd.txt","a",encoding="utf-8") as odd:
#                 odd.write(i + "\n")

# # Q12
# with open("raw.txt", "r", encoding="utf-8") as file:
#     lines = file.readlines()
# with open("clean.txt", "w", encoding="utf-8") as file:
#     for line in lines:
#         if line.strip():
#             file.write(line)

# # Q13
# with open("./message13.txt","r",encoding="utf-8") as file:
#     text = file.read().split()
#     keyword = 'python' 
#     count=0
#     for i in text:
#         if keyword.lower()==i.lower():
#             count+=1
#     print(count)

# # Q14
# with open("./marks14.txt", "r", encoding="utf-8") as file:
#     lines = file.readlines()
# with open("result.txt", "w", encoding="utf-8") as result:
#     for line in lines:
#         if line.strip():
#             name, marks = line.split()
#             marks = int(marks)
#             if marks >= 40:
#                 result.write(name + " Pass\n")
#             else:
#                 result.write(name + " Fail\n")

# # Q15
# with open("diary.txt", "r", encoding="utf-8") as file:
#     sentence = file.read()

# if repr(sentence[-1]) == repr("\n"):
#     hasNextLine = True
# else:
#     hasNextLine = False

# with open("./diary.txt", "a", encoding="utf-8") as file:
#     if hasNextLine:
#         file.write("Day 2: Learned file handling")
#     else:
#         file.writelines(["\nDay 2: Learned file handling"])