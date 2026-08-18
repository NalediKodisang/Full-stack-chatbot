# =========================================
# IMPORT SQLITE
# Python already includes SQLite support,
# so we don't need to install anything.
# =========================================

import sqlite3


# =========================================
# DATABASE LOCATION
# This is where our ShopAssist database
# file will be stored.
# =========================================

DATABASE = "database/shopassist.db"


# =========================================
# GET DATABASE CONNECTION
# Opens a connection to our SQLite database.
# =========================================

def get_db_connection():

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    return connection


# =========================================
# INITIALIZE DATABASE
# Creates our database tables if they
# don't already exist.
# =========================================

def init_db():

    connection = get_db_connection()


    # =========================================
    # CONVERSATIONS TABLE
    # Stores individual chat conversations.
    # =========================================

    connection.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)


    # =========================================
    # MESSAGES TABLE
    # Stores every user and AI message.
    # =========================================

    connection.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (conversation_id)
            REFERENCES conversations (id)
        )
    """)


    # =========================================
    # SAVE DATABASE CHANGES
    # =========================================

    connection.commit()


    # =========================================
    # CLOSE DATABASE CONNECTION
    # =========================================

    connection.close()

    # =========================================
# CREATE CONVERSATION
# Creates a new anonymous conversation
# and returns its ID.
# =========================================

def create_conversation():

    connection = get_db_connection()

    cursor = connection.execute("""
        INSERT INTO conversations DEFAULT VALUES
    """)

    connection.commit()

    conversation_id = cursor.lastrowid

    connection.close()

    return conversation_id


# =========================================
# SAVE MESSAGE
# Saves a user or AI message inside a
# specific conversation.
# =========================================

def save_message(conversation_id, role, content):

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO messages (conversation_id, role, content)
        VALUES (?, ?, ?)
    """, (conversation_id, role, content))

    connection.commit()

    connection.close()