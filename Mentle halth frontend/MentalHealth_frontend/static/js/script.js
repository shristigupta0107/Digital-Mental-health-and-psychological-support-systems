// ---------------------------
// Load Sentiment Model
// ---------------------------
let sentimentModel;

async function loadModel() {
    sentimentModel = await tf.loadLayersModel(
        "https://storage.googleapis.com/tfjs-models/tfjs/sentiment_cnn_v1/model.json"
    );
    console.log("Sentiment model loaded");
}
loadModel();

// ---------------------------
// Sentiment Prediction
// ---------------------------
function predictSentiment(text) {
    const vocabulary = "abcdefghijklmnopqrstuvwxyz0123456789 ";
    const maxLen = 100;

    text = text.toLowerCase().replace(/[^a-z0-9 ]/g, "");

    const encoded = Array.from(text.slice(0, maxLen)).map(c => vocabulary.indexOf(c));

    while (encoded.length < maxLen) encoded.push(0);

    const input = tf.tensor([encoded]);
    const prediction = sentimentModel.predict(input);
    return prediction.dataSync()[0]; // 0 = negative, 1 = positive
}

// ---------------------------
// BOT RESPONSE USING ML
// ---------------------------
function getBotResponse(message) {
    const score = predictSentiment(message);

    if (score < 0.3) {
        return "I sense a lot of negative emotions there. Do you want to tell me what hurt you the most?";
    }
    if (score < 0.6) {
        return "I understand… seems like you’re going through something. Want to talk more about it?";
    }
    return "I’m glad you're feeling a bit positive. What led to this feeling?";
}

// ---------------------------
// CHAT HANDLING
// ---------------------------
const chatBox = document.querySelector(".chat-box");
const userInput = document.querySelector("#user-input");
const sendBtn = document.querySelector("#send-btn");

// Display user's message
function addUserMessage(msg) {
    let div = document.createElement("div");
    div.className = "user-message";
    div.innerText = msg;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Display bot's message
function addBotMessage(msg) {
    let div = document.createElement("div");
    div.className = "bot-message";
    div.innerText = msg;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Send message function
function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") return;

    addUserMessage(message);

    // Get bot response
    setTimeout(() => {
        const reply = getBotResponse(message);
        addBotMessage(reply);
    }, 400);

    userInput.value = "";
}

// Button click
sendBtn.addEventListener("click", sendMessage);

// Press Enter to send
userInput.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});
