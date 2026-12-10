document.getElementById("sendBtn").addEventListener("click", sendMessage);

function sendMessage() {
    let input = document.getElementById("userInput");
    let msg = input.value.trim();

    if (msg === "") return;

    addUserMessage(msg);
    input.value = "";

    setTimeout(() => {
        addBotMessage(botReply(msg));
    }, 500);
}

function addUserMessage(text) {
    let chat = document.getElementById("chatBox");
    let div = document.createElement("div");
    div.classList.add("user-msg", "bubble");
    div.innerText = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function addBotMessage(text) {
    let chat = document.getElementById("chatBox");
    let div = document.createElement("div");
    div.classList.add("bot-msg", "bubble");
    div.innerText = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

// Simple static replies — later we'll replace with ML
function botReply(userText) {
    userText = userText.toLowerCase();

    if (userText.includes("sad") || userText.includes("down")) {
        return "I'm sorry you're feeling this way. Want to talk about what's bothering you?";
    }

    if (userText.includes("stress") || userText.includes("tension")) {
        return "Stress can feel overwhelming. Try taking a slow deep breath. What triggered the stress?";
    }

    if (userText.includes("happy") || userText.includes("good")) {
        return "That's great to hear! What's making you feel happy today?";
    }

    return "I understand. Tell me more about how you're feeling.";
}
