from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

history = []

@app.route('/')
def home():
    return """
    <h2>✅ Server JSON-RPC aktif</h2>
    <p>Gunakan endpoint <b>/rpc</b> untuk kirim request, atau buka <a href='/rpc'>/rpc</a> untuk lihat history.</p>
    """

@app.route('/rpc', methods=['GET', 'POST'])
def rpc():
    if request.method == 'GET':
        # Tampilkan history dalam HTML tabel
        if not history:
            return "<h3>📭 Belum ada request dari client.</h3>"

        template = """
        <h2>📜 History Request Client</h2>
        <table border="1" cellpadding="5" cellspacing="0">
            <tr>
                <th>ID</th>
                <th>Method</th>
                <th>Params</th>
            </tr>
            {% for req in history %}
            <tr>
                <td>{{ req.id }}</td>
                <td>{{ req.method }}</td>
                <td>{{ req.params }}</td>
            </tr>
            {% endfor %}
        </table>
        """
        return render_template_string(template, history=history)

    # Kalau POST → proses JSON-RPC
    data = request.get_json()
    method = data.get("method")
    params = data.get("params", [])

    history.append({
        "id": data.get("id"),
        "method": method,
        "params": params
    })

    response = {
        "jsonrpc": "2.0",
        "id": data.get("id")
    }

    if method == "sample.add":
        response["result"] = params[0] + params[1]
    elif method == "sample.multiply":
        response["result"] = params[0] * params[1]
    elif method == "sample.subtract":
        response["result"] = params[0] - params[1]
    else:
        response["error"] = {"code": -32601, "message": "Method not found"}

    return jsonify(response)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
