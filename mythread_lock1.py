import threading
import time
import os
from threading import Thread

# Lock Definition
threadLock = threading.Lock()


class MyThreadClass(Thread):
   def __init__(self, name):
      Thread.__init__(self)
      self.name = name
   def run(self):
      threadLock.acquire()
      try:
          print("---> " + self.name + " running, belonging to process ID " + str(os.getpid()) + "\n")
          # Computation done while lock held
          squares = [i*i for i in range(1000000)]
          print("---> " + self.name + " over\n")
      finally:
          threadLock.release()


def main():
    start_time = time.time()

    threads = [MyThreadClass("Thread#" + str(i)) for i in range(1, 10)]

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    print("End")
    print("--- %s seconds ---" % (time.time() - start_time))


if __name__ == "__main__":
    main()
