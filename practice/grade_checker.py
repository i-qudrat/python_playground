students = [
    {"name": "Sam", "scores": [80, 90]},
    {"name": "David", "scores": [55, 60]},
    {"name": "Mercy", "scores": [90, 30]}

]

def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    average = total / len(scores)
    return average

def grade_for(avg):
    if 70 <= avg <= 100:
        return 'A'
    elif 60 <= avg <= 69:
        return 'B'
    elif 50 <= avg <= 59:
        return 'C'
    elif 45 <= avg <= 49:
        return 'D'
    elif 40 <= avg <= 44:
        return 'E'
    else:
        return 'F'

for student in students:
    # name, value = student.values()
    name = student['name']
    value = student['scores']
    avg = calculate_average(value)
    print(f'{name}: Average: {avg}, Grade: {grade_for(avg)}')

