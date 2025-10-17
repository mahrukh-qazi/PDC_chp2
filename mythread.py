import time
import os
from random import randint
from threading import Thread


class MyThreadClass(Thread):
   def __init__(self, name):
      Thread.__init__(self)
      self.name = name
   def run(self):
      print("---> " + self.name + " running, belonging to process ID " + str(os.getpid()) + "\n")
      # Computation: Calculate squares for numbers 0 to 999,999
      squares = [i*i for i in range(1000000)]
      print("---> " + self.name + " over\n")


def main():
    start_time = time.time()

    # Thread Creation
    threads = [MyThreadClass("Thread#" + str(i)) for i in range(1, 10)]

    # Thread Running
    for t in threads:
        t.start()

    # Thread joining
    for t in threads:
        t.join()

    # End
    print("End")

    # Execution Time
    print("--- %s seconds ---" % (time.time() - start_time))


if __name__ == "__main__":
    main()
