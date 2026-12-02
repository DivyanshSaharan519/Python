# # Q1
# numbers = [12,7,19,4,25]
# print("First:",numbers[0])
# print("Last:",numbers[-1])


# # Q2
# names = ["Aman","Rahul","Priya","Riya","Karan"]
# names[1]="Divyansh"
# print(names)


# # Q3
# numbers = [10,20,30,40,50]
# for i in numbers:
#     print(i)


# # Q4
# numbers = [10,20,30]
# numbers.append(40)
# print("Append:",numbers)

# numbers.insert(1,15)
# print("Insert:",numbers)

# numbers.extend([50,60])
# print("Extend:",numbers)


# # Q5
# numbers = [10,20,30,40,50]
# numbers.remove(30)
# print("Remove:",numbers)

# numbers.pop()
# print("Pop:",numbers)


# # Q6
# numbers = [10,20,30,40,50]
# print(30 in numbers)


# # Q7
# numbers = [5,10,15,20,25,30]
# print("Length:",len(numbers))


# # Q8
# numbers = [10,20,30,40,50,60,70,80,90,100]
# print(numbers[:5])


# # Q9
# numbers = [10,20,30,40,50,60,70,80]
# print(numbers[::2])


# # Q10
# numbers = [1,2,3,4,5]
# print(numbers[::-1])
# print("Original:",numbers)


# # Q11
# mat = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# print(mat[1][1])


# # Q12
# mat = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in mat:
#     for j in i:
#         print(j,end=" ")
#     print()


# # Q13
# mat = [
#     [1,2],
#     [3,4]
# ]
# total = 0
# for i in mat:
#     for j in i:
#         total = total+j
# print("Sum:",total)


# # Q14
# a = [
#     [1,2],
#     [3,4]
# ]
# b = [
#     [5,6],
#     [7,8]
# ]
# result = [
#     [0,0],
#     [0,0]
# ]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         result[i][j]=a[i][j]+b[i][j]
# print(result)