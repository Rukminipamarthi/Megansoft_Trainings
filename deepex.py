import copy

# Original student records
students = [
    ["Rukku", 85],
    ["keerti", 90],
    ["prani", 75]
]

# Creating shallow copy
backup = copy.copy(students)

# Updating Priya's marks

print("Original Student Records:", students)
