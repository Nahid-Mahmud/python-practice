# multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O bound tasks like reading files or fetching data from APIs
#                  threading.Thread(target=my_function)

import threading
import time


def walk_dog():
    time.sleep(8)
    print("You finish walking the dog")


def take_out_trash():
    time.sleep(2)
    print("You take out the trash")


def get_mail():
    time.sleep(4)
    print("You get the mail")


chrore1 = threading.Thread(target=walk_dog)
chrore1.start()


chrore2 = threading.Thread(target=take_out_trash)
chrore2.start()


chrore3 = threading.Thread(target=get_mail)
chrore3.start()

chrore1.join()
chrore2.join()
chrore3.join()

print("all finished")
