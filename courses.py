courses = []

def add_course(name, duration_months):
    course = {
        "name": name,
        "duration_months": duration_months
    }
    courses.append(course)
    return course

print(add_course("Python dasturlash", 6))