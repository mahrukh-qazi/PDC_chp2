import threading
import time
import random


class Box:
    def __init__(self):
        self.lock = threading.RLock()
        self.total_items = 0

    def execute(self):
        with self.lock:
            # Heavy computation inside locked section
            squares = [i*i for i in range(1000000)]

    def add(self):
        with self.lock:
            self.execute()

    def remove(self):
        with self.lock:
            self.execute()


def adder(box, times):
    print("Adding computation {} times \n".format(times))
    while times:
        box.add()
        time.sleep(1)
        times -= 1
        print("Completed one add computation --> {} times remaining \n".format(times))


def remover(box, times):
    print("Removing computation {} times \n".format(times))
    while times:
        box.remove()
        time.sleep(1)
        times -= 1
        print("Completed one remove computation --> {} times remaining \n".format(times))


def main():
    times_adder = 3
    times_remover = 3
    box = Box()

    t1 = threading.Thread(target=adder, args=(box, times_adder))
    t2 = threading.Thread(target=remover, args=(box, times_remover))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__ == "__main__":
    main()
