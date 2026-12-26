
import time

def get_courses():
    print("Fetching courses...")
    time.sleep(3)

    courses = ["Python", "ReactJS", "MySQL"]
    return courses


print("Application Started")

result = get_courses()

print("Courses:", result)

print("Application Completed")
