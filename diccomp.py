students = ["Ravi", "Priya", "John", "Anu"]
marks = [85, 92, 65, 78]

result = {students[i]: marks[i] for i in range(len(students))}


print(result)