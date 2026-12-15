import multiprocessing

def task():
    print("Hello from Process!")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)
    p2 = multiprocessing.Process(target=task)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All processes completed")

    import multiprocessing

def square(n):
    print("Square:", n * n)

if __name__ == "__main__":
    numbers = [2, 3, 4, 5]

    processes = []

    for num in numbers:
        p = multiprocessing.Process(target=square, args=(num,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("Work Completed")

    import multiprocessing

def hello():
    print("Hello")

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=hello)
    p2 = multiprocessing.Process(target=hello)
    p3 = multiprocessing.Process(target=hello)

    p1.start()
    p2.start()
    p3.start()