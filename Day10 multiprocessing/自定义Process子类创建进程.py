import os
import time
import multiprocessing


class Worker(multiprocessing.Process):
    def run(self):
        print("进程id：", os.getpid(), "\t父进程id：", os.getppid())

        
if __name__ == "__main__":
    processes = []
    for i in range(5):
        p=Worker()
        p.start()
        processes.append(p)
    for p in processes:
        p.join()  # 等待进程完成