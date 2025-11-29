import time
import threading
import multiprocessing

# Тяжёлая CPU-bound функция
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

N = 32               # уровень нагрузки
TASKS = [N] * 10     # 10 одинаковых задач


# ---------------------------
# Последовательное выполнение
# ---------------------------
start = time.perf_counter()
for n in TASKS:
    fib(n)
end = time.perf_counter()
print("Sequential:", end - start)


# ---------------------------
# Потоки (threading)
# ---------------------------
def thread_worker(n):
    fib(n)

threads = []
start = time.perf_counter()

for n in TASKS:
    t = threading.Thread(target=thread_worker, args=(n,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.perf_counter()
print("Threading:", end - start)


# ---------------------------
# Процессы (multiprocessing)
# ---------------------------
def process_worker(n):
    fib(n)

start = time.perf_counter()

with multiprocessing.Pool(processes=10) as pool:
    pool.map(process_worker, TASKS)

end = time.perf_counter()
print("Multiprocessing:", end - start)
