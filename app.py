from flask import Flask, render_template, request, jsonify
import nltk
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt')
app = Flask(__name__)

# Define pairs of patterns and responses
responses = {
    'hello': 'Hi there! How can I help you?',
    'hi': 'Hello! Ask me anything.',
    'how are you': 'I am just a bot, but I am doing great!',
    'what is your name': 'I am a chatbot built with NLTK!',
    'bye': 'Goodbye! Have a nice day.',
    'help': 'Sure! I can help you with general queries.',
}

# Function to get response
def get_response(user_input):
    user_input = user_input.lower()
    tokens = word_tokenize(user_input)

    for key in responses:
        if key in user_input or key in tokens:
            return responses[key]
    
    return "Sorry, I don't understand that."

# Route for the main page
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle chatbot requests
@app.route('/get_response', methods=['POST'])
def chatbot_response():
    user_input = request.json['message']
    if user_input.lower() in ['bye', 'exit', 'quit']:
        response = responses.get('bye')
    else:
        response = get_response(user_input)
    return jsonify({'response': response})

if __name__ == "__main__":
    app.run(debug=True)
