/* =========================================
   GET ELEMENTS FROM THE HTML
   These connect JavaScript to our chat UI.
========================================= */

const messageInput = document.getElementById("message-input");

const sendButton = document.getElementById("send-button");

const chatMessages = document.getElementById("chat-messages");


/* =========================================
   AUTO-SCROLL
   Keeps the newest message visible.
========================================= */

function scrollToBottom() {

    chatMessages.scrollTop = chatMessages.scrollHeight;

}


/* =========================================
   ADD USER MESSAGE
   Creates a new message bubble for the user.
========================================= */

function addUserMessage(message) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", "user-message");

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);

    scrollToBottom();
}


/* =========================================
   ADD BOT MESSAGE
   Creates a new message bubble for ShopAssist.
========================================= */

function addBotMessage(message) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", "bot-message");

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);

    scrollToBottom();
}


/* =========================================
   SHOW TYPING INDICATOR
   Lets the user know the AI is thinking.
========================================= */

function showTypingIndicator() {

    const typingElement = document.createElement("div");

    typingElement.id = "typing-indicator";

    typingElement.classList.add("message", "bot-message");

    typingElement.textContent = "ShopAssist is typing...";

    chatMessages.appendChild(typingElement);

    scrollToBottom();
}


/* =========================================
   REMOVE TYPING INDICATOR
   Removes the loading message once the AI
   has finished responding.
========================================= */

function removeTypingIndicator() {

    const typingElement = document.getElementById("typing-indicator");

    if (typingElement) {

        typingElement.remove();

    }
}


/* =========================================
   GET BOT RESPONSE
   Sends the user's message to Flask.
========================================= */

async function getBotResponse(message) {

    const response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });


    /* =========================================
       CHECK FOR SERVER ERRORS
    ========================================= */

    if (!response.ok) {

        throw new Error("Server error");

    }


    const data = await response.json();

    return data.reply;
}


/* =========================================
   SEND MESSAGE
   Handles the complete conversation flow.
========================================= */

async function sendMessage() {

    const message = messageInput.value.trim();


    /* =========================================
       PREVENT EMPTY MESSAGES
    ========================================= */

    if (message === "") {

        return;

    }


    /* =========================================
       DISPLAY USER MESSAGE
    ========================================= */

    addUserMessage(message);


    /* =========================================
       CLEAR INPUT
    ========================================= */

    messageInput.value = "";


    /* =========================================
       SHOW AI TYPING INDICATOR
    ========================================= */

    showTypingIndicator();


    try {

        /* =========================================
           REQUEST AI RESPONSE
        ========================================= */

        const botReply = await getBotResponse(message);


        /* =========================================
           REMOVE TYPING INDICATOR
        ========================================= */

        removeTypingIndicator();


        /* =========================================
           DISPLAY AI RESPONSE
        ========================================= */

        addBotMessage(botReply);

    }


    /* =========================================
       HANDLE CONNECTION/SERVER ERRORS
    ========================================= */

    catch (error) {

        console.error(error);

        removeTypingIndicator();

        addBotMessage(
            "Sorry, I'm having trouble connecting right now. Please try again."
        );

    }

}


/* =========================================
   SEND BUTTON
   Allows the user to send by clicking.
========================================= */

sendButton.addEventListener("click", sendMessage);


/* =========================================
   ENTER KEY
   Allows the user to press Enter instead
   of clicking the Send button.
========================================= */

messageInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

});