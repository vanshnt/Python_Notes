# 4. Sequential execution: Write two functions, each printing a start message, 
# sleeping for 2 seconds, and printing a completion message. Call them sequentially and measure the total time.

import time

def task(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} ended")


start = time.time()


task("Task 1")
task("Task 2")

end = time.time()
print("All task done!")

print("Total time:", end - start, "seconds")
