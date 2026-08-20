# =========================================
# IMPORT FLASK
# Flask handles our web application,
# routes, requests, and browser sessions.
# =========================================

from flask import Flask, render_template, request, jsonify, session


# =========================================
# IMPORT GROQ
# Allows ShopAssist to communicate with
# the cloud-based AI model.
# =========================================

from groq import Groq


# =========================================
# IMPORT DOTENV
# Loads private environment variables
# from our .env file.
# =========================================

from dotenv import load_dotenv


# =========================================
# IMPORT OS
# Allows Python to access environment
# variables such as our API key.
# =========================================

import os


# =========================================
# IMPORT DATABASE FUNCTIONS
# Allows ShopAssist to create conversations
# and save messages in SQLite.
# =========================================

from database.database import (
    init_db,
    create_conversation,
    save_message
)


# =========================================
# LOAD ENVIRONMENT VARIABLES
# Reads the values stored in our .env file.
# =========================================

load_dotenv()


# =========================================
# CREATE FLASK APPLICATION
# Creates our ShopAssist Flask application.
# =========================================

app = Flask(__name__)


# =========================================
# SECRET KEY
# Allows Flask to securely manage
# anonymous browser sessions.
# =========================================

# =========================================
# FLASK SECRET KEY
# Loads the secret key from the environment
# so it is not stored directly in our code.
# =========================================

app.secret_key = os.getenv("FLASK_SECRET_KEY")


# =========================================
# GET GROQ API KEY
# Retrieves the private API key from
# the environment instead of hard-coding it.
# =========================================

groq_api_key = os.getenv("GROQ_API_KEY")


# =========================================
# CREATE GROQ CLIENT
# Creates a connection between our Flask
# application and the Groq AI service.
# =========================================

client = Groq(
    api_key=groq_api_key
)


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
# Displays the ShopAssist landing page.
# =========================================

@app.route("/")
def home():

    return render_template("landing.html")


# =========================================
# CHAT PAGE ROUTE
# Displays the actual ShopAssist chatbot
# interface, reached via the landing page.
# =========================================

@app.route("/app")
def chat_page():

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
    # Retrieves the conversation associated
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
    # SEND MESSAGE TO GROQ
    # Sends the user's message to the
    # cloud-based AI model.
    # =========================================

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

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
    # Extracts the text generated by
    # the Groq AI model.
    # =========================================

    bot_reply = response.choices[0].message.content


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
    # Sends the AI response back to JavaScript.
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