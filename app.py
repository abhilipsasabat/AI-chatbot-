from flask import Flask, render_template, request, jsonify
from nltk.chat.util import Chat, reflections

app = Flask(__name__)

# Chat patterns
pairs = [
    ["hi|hello|hey", ["Hello!", "Hi there!"]],
    ["what is your name?", ["I am your web chatbot 🤖"]],
    ["how are you?", ["I am doing great!"]],
    ["what can you do?", ["I can chat with you on web!"]],
    ["bye", ["Goodbye!"]],
]

chatbot = Chat(pairs, reflections)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.form["msg"]
    response = chatbot.respond(user_input)

    if response is None:
        response = "Sorry, I didn't understand."

    return jsonify(response=response)

if __name__ == "__main__":
    app.run(debug=True)