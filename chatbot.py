from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)


corpus = {
    "hello": "Hi there! Nice to meet you!",
    "questions": "I can answer simple questions.",
    "who are you": "I am a simple rule-based chatbot here to assist you.",
    "how are you": "I'm fine, thank you! How can I help you?",
    "feeling today": "I'm feeling awesome today!",
    "what is ai": "AI stands for Artificial Intelligence, which is the simulation of human intelligence in machines.",
    "working hours": "We are open from 9 AM to 5 PM, Monday to Friday.",
    "location": "We are located at Main Street, City Center.",
    "services": "We offer customer support, product sales, and technical assistance.",
    "contact": "You can contact us at support@example.com or call 123-456-7890.",
    "goodbye": "Goodbye! Have a nice day."
}

questions = list(corpus.keys())

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def chatbot_response(user_input):
    if not user_input.strip():
        return "Please say something."
    
    user_input = user_input.lower().strip()


    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X).flatten()

    best_match = similarity.argmax()
    score = similarity[best_match]

    if score < 0.3: 
        return "Sorry, I didn’t understand that."
    return corpus[questions[best_match]]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    data = request.get_json(silent=True) or {}
    user_input = data.get("message", "")
    reply = chatbot_response(user_input)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)

