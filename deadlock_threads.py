# import threading
# import time

# lock=threading.Lock()

# a=10;b=20;c=30;temp=0

# def A():
#     global a,b,c,temp
#     with lock:
#         a=10
#         time.sleep(3)
#         a=c
#         print(a,b,c)


# def B():
#     global a,b,c,temp
#     with lock:
#         b=a
#         time.sleep(3)
#         print(a,b,c)

# def C():
#     global a,b,c,temp
#     with lock:
#         c=b
#         time.sleep(3)
#         print(a,b,c)

# A()

# t1=threading.Thread(target=A)
# t2=threading.Thread(target=B)
# t3=threading.Thread(target=C)

# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()

import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def task1():
    with lock1:
        print("Task 1 acquired Lock 1")
        time.sleep(1)
        print("Task 1 waiting for Lock 2")
        with lock2:
            print("Task 1 acquired Lock 2")

def task2():
    with lock2:
        print("Task 2 acquired Lock 2")
        time.sleep(1)
        print("Task 2 waiting for Lock 1")
        with lock1:
            print("Task 2 acquired Lock 1")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Done")
