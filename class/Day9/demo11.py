l1=[11,22,33]
print(l1)
for value in l1:
    print(value)

l1.append(44)
print(l1)

l1.insert(2,28)
print(l1)

l1.pop()

l1.remove(22)
print(l1)

student=["Ram",21,20242,10]
print(f"Student Roll num={student[2]},student Name={student[0]},std={student[3]},Age={student[1]} ")