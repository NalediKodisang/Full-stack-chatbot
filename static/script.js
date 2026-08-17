const messageInput = document.getElementById("message-input");

const sendButton = document.getElementById("send-button");

const chatMessages = document.getElementById("chat-messages");


function addUserMessage(message) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", "user-message");

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);
}


function addBotMessage(message) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", "bot-message");

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);
}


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

    const data = await response.json();

    return data.reply;
}


sendButton.addEventListener("click", async function() {

    const message = messageInput.value;

    if (message.trim() === "") {
        return;
    }

    addUserMessage(message);

    messageInput.value = "";

    const botReply = await getBotResponse(message);

    addBotMessage(botReply);

});