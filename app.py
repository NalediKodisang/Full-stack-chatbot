# =========================================
# IMPORT FLASK
# Flask provides the tools needed to build
# our web application and handle requests.
# session allows us to remember an anonymous
# conversation for the current browser.
# =========================================

from flask import Flask, render_template, request, jsonify, session


# =========================================
# IMPORT OLLAMA
# Allows our Flask application to communicate
# with the Llama 3 AI model.
# =========================================

import ollama


# =========================================
# IMPORT DATABASE FUNCTIONS
# These functions allow Flask to create
# conversations and save messages in SQLite.
# =========================================

from database.database import (
    init_db,
    create_conversation,
    save_message
)


# =========================================
# CREATE FLASK APPLICATION
# Creates our ShopAssist Flask application.
# =========================================

app = Flask(__name__)


# =========================================
# SECRET KEY
# Allows Flask to securely manage the
# anonymous browser session.
#
# We will move this into an environment
# variable before deploying the application.
# =========================================

app.secret_key = "shopassist-development-key"


# =========================================
# INITIALIZE DATABASE
# Creates the SQLite database tables
# when the application starts.
# =========================================

init_db()


# =========================================
# SHOPASSIST SYSTEM PROMPT
# Defines how our AI customer-support
# assistant should behave.
# =========================================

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


# =========================================
# HOME ROUTE
# Displays the ShopAssist chatbot interface.
# =========================================

@app.route("/")
def home():

    return render_template("index.html")


# =========================================
# CHAT ROUTE
# Receives the user's message and returns
# the AI response.
# =========================================

@app.route("/chat", methods=["POST"])
def chat():

    # =========================================
    # GET USER MESSAGE
    # Reads the JSON data sent by JavaScript.
    # =========================================

    data = request.get_json()

    user_message = data["message"]


    # =========================================
    # CREATE ANONYMOUS CONVERSATION
    # If this browser doesn't already have
    # a conversation, create a new one.
    # =========================================

    if "conversation_id" not in session:

        session["conversation_id"] = create_conversation()


    # =========================================
    # GET CONVERSATION ID
    # Retrieves the conversation ID associated
    # with this browser session.
    # =========================================

    conversation_id = session["conversation_id"]


    # =========================================
    # SAVE USER MESSAGE
    # Stores the user's message in SQLite.
    # =========================================

    save_message(
        conversation_id,
        "user",
        user_message
    )


    # =========================================
    # SEND MESSAGE TO LLAMA 3
    # Sends the user's message to Ollama
    # together with our ShopAssist instructions.
    # =========================================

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


    # =========================================
    # GET AI RESPONSE
    # Extracts the actual text generated
    # by Llama 3.
    # =========================================

    bot_reply = response["message"]["content"]


    # =========================================
    # SAVE AI RESPONSE
    # Stores ShopAssist's response in SQLite.
    # =========================================

    save_message(
        conversation_id,
        "assistant",
        bot_reply
    )


    # =========================================
    # RETURN RESPONSE TO FRONTEND
    # Sends the AI response back to JavaScript
    # as JSON.
    # =========================================

    return jsonify({
        "reply": bot_reply
    })


# =========================================
# START FLASK APPLICATION
# Runs the application when we execute:
# python app.py
# =========================================

if __name__ == "__main__":

    app.run(debug=True)