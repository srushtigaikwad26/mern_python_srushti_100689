import time
def get_message():
    time.sleep(3)
    return "Hello World"
print("Application started")
message=get_message()
print(message)
print("Application Completed")