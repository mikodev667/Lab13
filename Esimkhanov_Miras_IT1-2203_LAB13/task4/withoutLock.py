import threading

counter = 0

def inc():
    global counter
    for _ in range(100000):
        counter += 1

threads = []

for _ in range(5):
    t = threading.Thread(target=inc)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("Without Lock:", counter)
