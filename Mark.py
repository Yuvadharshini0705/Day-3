m1 = float(input("Enter mark 1: "))
m2 = float(input("Enter mark 2: "))
m3 = float(input("Enter mark 3: "))
with open("marks.txt", "w") as file:
    file.write(f"{m1}\n{m2}\n{m3}")
with open("marks.txt", "r") as file:
    marks = file.readlines()
marks = [float(m.strip()) for m in marks]
average = sum(marks) / len(marks)
print("Marks:", marks)
print("Average:", average)
