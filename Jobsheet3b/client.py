import requests
import json

url = "http://localhost:5000/rpc"
payload = {
    "jsonrpc": "2.0",
    "method": "sample.multiply",
    "params": [6, 7],
    "id": 1
}

headers = {"Content-Type": "application/json"}
response = requests.post(url, data=json.dumps(payload), headers=headers)
print(response.json())
