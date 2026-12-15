import time

# def usingWhile():
#     i = 0
#     while i<60:
#         i = i+1
#         print(i)

# def usingFor():
#     for i in range(60):
#         print(i)

# init = time.time()
# usingFor()
# t1 = time.time() - init
# init = time.time()
# usingWhile()
# print(time.time() - init)
# print(t1)

# print(4)
# time.sleep(6)
# print("This is printed after 3 seconds")


t =time.localtime()
formatted_time = time.strftime("%Y-%m-%d %H:%M;%S",t)

print(formatted_time)

