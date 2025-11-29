import time
import requests
import threading

urls = [
    "https://picsum.photos/200/300",
] * 20

def download(url):
    requests.get(url).content

threads = []
start = time.perf_counter()

for u in urls:
    t = threading.Thread(target=download, args=(u,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.perf_counter()
print("Threading:", end - start)
