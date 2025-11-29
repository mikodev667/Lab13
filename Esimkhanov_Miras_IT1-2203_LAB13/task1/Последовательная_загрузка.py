import time
import requests

urls = [
    "https://picsum.photos/200/300",
] * 20  # 20 одинаковых URL для теста

def download(url):
    return requests.get(url).content

start = time.perf_counter()
for u in urls:
    download(u)
end = time.perf_counter()

print("Sequential:", end - start)
