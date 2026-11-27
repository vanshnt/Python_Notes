
# 8. Shared counter with lock: Create a shared counter starting at zero. 
# Use two threads to increase it 50,000 times each. Protect the increment using threading.Lock() 
# and print the final count.

import threading

lock = threading.Lock()

count = 0
def counter():
    global count
    
    for i in range(50000):
        with lock:
            count += 1
            
t1 = threading.Thread(target=counter)
t2 = threading.Thread(target=counter)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)