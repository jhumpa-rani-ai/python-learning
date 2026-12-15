# import threading

# def task1():
#     print("Task 1 is running")

# def task2():
#     print("Task 2 is running")

# t1 = threading.Thread(target=task1)
# t2 = threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("All tasks completed")


import threading
import time

def student():
    for i in range(1, 4):
        print("Student:", i)
        time.sleep(1)

def teacher():
    for i in range(1, 4):
        print("Teacher:", i)
        time.sleep(1)

t1 = threading.Thread(target=student)
t2 = threading.Thread(target=teacher)

t1.start()
t2.start()

t1.join()
t2.join()

print("Work Completed")