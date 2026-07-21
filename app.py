import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def get_current_weather(location: str) -> str:
    return f"The weather in {location} is sunny and 75°F."

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    tools=[get_current_weather]
)

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/agent", methods=["POST"])
def agent():
    data = request.json
    user_prompt = data.get("prompt", "")
    
    response = model.generate_content(user_prompt)
    
    return jsonify({"response": response.text})

if __name__ == "__main__":
    app.run(debug=True, port=5000)