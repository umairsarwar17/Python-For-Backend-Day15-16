marks = []
for i in range(5):
    m = int(input("Enter mark: "))
    marks.append(m)
print("All Marks:", marks)
print("Average:", sum(marks)/len(marks))
