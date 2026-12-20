from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print("Received update:", data)
    # Yahan aap messages process kar sakte ho
    return jsonify({"ok": True})

@app.route('/')
def health():
    return "Webhook server running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
