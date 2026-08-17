from flask import Flask, render_template, request, jsonify
import ollama

app = Flask(__name__)


SYSTEM_PROMPT = """
You are ShopAssist, a helpful customer support assistant
for an e-commerce store.

Rules:
- Be polite and professional.
- Answer clearly.
- If you do not know something, say so.
- Ask for an order number before checking order status.
- Keep responses under 100 words.
"""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"]

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    bot_reply = response["message"]["content"]

    return jsonify({
        "reply": bot_reply
    })


if __name__ == "__main__":
    app.run(debug=True)