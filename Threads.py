import threading
import time

counter = 0

def dec():
    global counter
    while True:
        counter-=1
        time.sleep(1)
        print(counter)
        if(counter==1000):
            break

def inc():
    global counter
    while True:
        counter+=1
        time.sleep(1)
        print(counter)
        if(counter==1000):
            break

t1=threading.Thread(target=inc)
t2=threading.Thread(target=dec)
t1.start()
t2.start()
t1.join()
t2.join()