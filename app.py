from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    language = request.json.get('language', 'en')
    
    print(f"User ({language}): {user_message}")  # Debug log
    
    bot_response = get_response(user_message, language)
    
    print(f"Bot: {bot_response}")  # Debug log
    
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)