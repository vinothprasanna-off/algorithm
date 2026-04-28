
students = []  

n = int(input("Enter number of students: "))  

for i in range(n):  
    name = input("Enter name: ")  
    marks = int(input("Enter marks: "))  
    students.append([name, marks])  

for i in range(n):  
    for j in range(0, n-i-1):  
        if students[j][1] < students[j+1][1]:  
            students[j], students[j+1] = students[j+1], students[j]  

print("Sorted Records:")  
for s in students:  
    print(s[0], "-", s[1])  

total = sum(s[1] for s in students)  
avg = total / n  

print("Average:", avg)  