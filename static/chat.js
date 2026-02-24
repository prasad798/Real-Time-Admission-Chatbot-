const chatBox = document.getElementById('chatBox');
const input = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');

// ✅ Append message to chat box
function appendMessage(text, from = 'bot') {
  const div = document.createElement('div');
  div.className = (from === 'user') ? 'user-msg' : 'bot-msg';

  const bubble = document.createElement('div');
  bubble.className = 'msg-bubble';
  bubble.innerText = text;

  div.appendChild(bubble);
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// ✅ Send message to server
async function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  // Show user message
  appendMessage(text, 'user');
  input.value = '';

  try {
    const res = await fetch("http://127.0.0.1:5000/api/chat" ,
      { 

      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });

    let j = {};
    if (res.headers.get("content-type")?.includes("application/json")) {
      j = await res.json();
    } else {
      throw new Error("Invalid server response");
    }

    if (res.ok && j.ok) {
      appendMessage(j.response || "Bot didn’t reply");
    } else {
      appendMessage("❌ Error: " + (j.error || "Something went wrong"));
    }
  } catch (err) {
    appendMessage("⚠️ Server error, please try again later");
    console.error(err);
  }
}

// ✅ Event listeners
if (sendBtn && input) {
  sendBtn.addEventListener('click', sendMessage);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') sendMessage();
  });
}
