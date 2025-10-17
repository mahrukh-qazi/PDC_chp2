import logging
import threading
import time
import random

LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

semaphore = threading.Semaphore(0)

def consumer():
    logging.info('Consumer is waiting')
    semaphore.acquire()
    # Computation after acquiring semaphore
    squares = [i*i for i in range(1000000)]
    logging.info('Consumer finished computation')


def producer():
    time.sleep(3)
    # Computation before signalling semaphore
    squares = [i*i for i in range(1000000)]
    logging.info('Producer finished computation and releasing semaphore')
    semaphore.release()


def main():
    for i in range(5):
        t1 = threading.Thread(target=consumer)
        t2 = threading.Thread(target=producer)

        t1.start()
        t2.start()

        t1.join()
        t2.join()


if __name__ == "__main__":
    main()
