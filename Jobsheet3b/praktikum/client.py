import requests

url = "http://localhost:5000/rpc"

payload = {"jsonrpc": "2.0", "method": "sample.add", "params": [5, 3], "id": 1}

res = requests.post(url, json=payload)

print(res.json())  
