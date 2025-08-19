const form = document.getElementById("chat-form");
const input = document.getElementById("userInput");
const messages = document.getElementById("messages");

function appendMessage(sender, text) {
  const wrapper = document.createElement("div");
  wrapper.className = `msg ${sender}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  wrapper.appendChild(bubble);
  messages.appendChild(wrapper);
  messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;

  appendMessage("user", text);
  input.value = "";

 
  const typing = document.createElement("div");
  typing.className = "msg bot";
  typing.innerHTML = "<div class='bubble'>...</div>";
  messages.appendChild(typing);
  messages.scrollTop = messages.scrollHeight;

  try {
    const res = await fetch("/get", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();
    typing.remove();
    appendMessage("bot", data.reply || "Hmm, I’m not sure.");
  } catch (err) {
    typing.remove();
    appendMessage("bot", "Network error. Please try again.");
  }
});
