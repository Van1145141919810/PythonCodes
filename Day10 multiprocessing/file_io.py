import time
import multiprocessing

# 向文件中写入数据
def write_file():
    with open("test.txt", "a") as f:
        for i in range(10):  # 限制循环次数
            f.write("hello world\n")
            f.flush()
            time.sleep(0.5)
    print("写入进程完成")

# 从文件中读取数据
def read_file():
    with open("test.txt", "r") as f:
        for _ in range(60):  # 限制循环次数
            time.sleep(0.1)
            print(f.read(1), end="", flush=True)
    print("\n读取进程完成")

if __name__ == "__main__":
    # 创建一个子进程用于写文件
    p1 = multiprocessing.Process(target=write_file)
    # 创建一个子进程用于读文件
    p2 = multiprocessing.Process(target=read_file)
    # 启动子进程
    p1.start()
    # 启动子进程
    p2.start()
    
    # 等待两个进程完成（重要！）
    p1.join()
    p2.join()
    print("所有进程完成，程序正常退出")


