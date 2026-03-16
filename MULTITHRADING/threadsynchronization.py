from threading import *
import time

class Flight:
    def __init__(self,available_seat):
        self.available_seat = available_seat
        self.l = Lock()

    def reserve(self,need_seat):
        self.l.acquire(blocking=True, timeout= -1)
        print("Available Seat", self.available_seat)
        if(self.available_seat >= need_seat):
            name = current_thread().name
            print(f'{need_seat} seat is reserved for {name}')
            self.available_seat -= need_seat
            time.sleep(4)
        else:
            print("Sorry! No Seat is Available")
        self.l.release()

f = Flight(2)
t1 = Thread(target=f.reserve, args=(1,), name='vaibhav')
t2 = Thread(target=f.reserve, args=(1,), name='satyarth')
t3 = Thread(target=f.reserve, args=(1,), name='sakshi')

t1.start()
t2.start()
t3.start()