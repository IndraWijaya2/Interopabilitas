const url = "http://127.0.0.1:5000/rpc";
const payload = {
  jsonrpc: "2.0",
  method: "sample.add",
  params: [12, 5],
  id: 3
};

fetch(url, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(payload)
})
  .then(res => res.json())
  .then(json => console.log(json))
  .catch(err => console.error(err));
