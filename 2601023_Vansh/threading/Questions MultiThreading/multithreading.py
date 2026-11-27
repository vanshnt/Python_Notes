import threading
import time

# def walk_dog():
#     time.sleep(8)
#     print(f"You walked your dog")

def walk_dog(name, petu):
    time.sleep(8)
    print(f"You walked your {name} {petu}")

def take_out_trash():
    time.sleep(4)
    print("You took your trash out")

def get_the_mail():
    time.sleep(5)
    print("You got the mail")

# walk_dog()
# take_out_trash()
# get_the_mail()


thread1 = threading.Thread(target=walk_dog, args=("PILU", "Kutta"))
thread1.start()
thread2 = threading.Thread(target=take_out_trash)
thread2.start()
thread3 = threading.Thread(target=get_the_mail)
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("ALl task complete")