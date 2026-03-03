from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message")

    if not user_message:
        return jsonify({"reply": "Please type something."})

    payload = {
        "model": MODEL_NAME,
        "prompt": user_message,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        # ✅ CORRECT KEY
        reply = result.get("response", "").strip()

        if not reply:
            reply = "No response from model."

        return jsonify({"reply": reply})

    except requests.exceptions.RequestException as e:
        return jsonify({"reply": "Error: " + str(e)})


if __name__ == "__main__":
    app.run(debug=True)