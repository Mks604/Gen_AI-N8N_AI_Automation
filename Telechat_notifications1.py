from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Your Bot Token (keep this safe)
BOT_TOKEN = "8494028310:AAG9xBFVv2114N2dskoMzSoxsgVwedKmfIo"

@app.route('/send-message', methods=['POST'])
def send_message():
    try:
        data = request.get_json()

        # Get values from payload
        chat_id = data.get("chat_id")
        message = data.get("message")

        # Validation
        if not chat_id or not message:
            return jsonify({"error": "chat_id and message are required"}), 400

        # Telegram API URL
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

        payload = {
            "chat_id": chat_id,
            "text": message
        }

        response = requests.post(url, json=payload)

        if response.status_code == 200:
            return jsonify({"status": "success", "response": response.json()})
        else:
            return jsonify({"status": "failed", "error": response.text}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)