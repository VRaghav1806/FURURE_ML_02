from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

API_KEY = "api_key"  
def ask_openai(message):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    return response.json()['choices'][0]['message']['content']

@app.route("/") 
def home():
    return render_template("index.html") 

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    reply = ask_openai(user_input)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
