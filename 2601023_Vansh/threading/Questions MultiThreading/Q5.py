# 5. Two threads: Modify Question 4 to run the functions using two threads. 
# Start both threads and use join() to wait for both. Measure and compare the time.

import threading
import time

def task(name):
    print(f"Starting: {name}")
    time.sleep(2)
    print(f"{name} Completed!")


t1 = threading.Thread(target=task, args=("Thread1",))
t2 = threading.Thread(target=task, args=("Thread2",))
end = time.time()
t1.start()
t2.start()

t1.join()
t2.join()
print("Process done!")
