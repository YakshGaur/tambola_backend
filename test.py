import requests

res = requests.post("http://127.0.0.1:5000/game/start")
print(res.json())
res = requests.post("http://127.0.0.1:5000/game/call")
print(res.json())
res = requests.post("http://127.0.0.1:5000/game/")
print(res.json())