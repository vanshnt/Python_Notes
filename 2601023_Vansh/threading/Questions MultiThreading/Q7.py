# 7. Three threads: Create three functions named download_file, send_email, 
# and generate_report. Simulate each task using sleep() with different durations. 
# Run all three using threads and wait for all of them using join().

import time
import threading

def download_file():
    print("Downloading File")
    time.sleep(6)
    print("Downloaded File")
    
def send_email():
    print("Sending Email")
    time.sleep(2)
    print("Sent Email")
        
def generate_report():
    print("Generating Email")
    time.sleep(4)
    print("Generated Email")


t1 = threading.Thread(target=download_file)
t2 = threading.Thread(target=send_email)
t3 = threading.Thread(target=generate_report)


t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print("ALL TASK DONE")