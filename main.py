# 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
from flask import Flask, request, jsonify, render_template
import requests
app=Flask(__name__)

API_KEY ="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"
API_URL="https://openrouter.ai/api/v1/chat/completions"

Headers={
    "Authorization" :f"Bearer {API_KEY}",
    "Content-Type":"applications/json",
    "HTTP-Referer": "http://localhost",

}

history=""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/debate",methods=["POST"])
def debate():
    global history
    user_input=request.json.get("user_input")
    topic=request.json.get("topic")
    bot_stance = request.json.get("bot_stance")
    user_stance = request.json.get("user_stance")


    history+=f"User({user_stance}):{user_input}\n "

    messages = [
        {
            "role": "system",
            "content": "You are a debate bot AI. Keep your arguments short, clear, and under 150 words."
        },
        {
            "role": "user",
            "content": f"Topic: {topic}\nStance: {bot_stance}\nHistory:\n{history}\nMake a concise argument."
        }
    ]

    data={
        "model": "openai/gpt-3.5-turbo",  # Model used on OpenRouter API
        "messages": messages,
        "max_tokens": 150,  # Limits response length (short reply)
        "temperature": 0.7
    }

    response = requests.post(API_URL, headers=Headers, json=data)
    result = response.json()
    print("OpenRouter API response:", result)  # Debug print

    if "error" in result:
        return jsonify({"error": result["error"]["message"]}), 400

    bot_response = result["choices"][0]["message"]["content"]
    return jsonify({"bot_response": bot_response})


if __name__ == "__main__":
    app.run(debug=True)
#
# import os
# import requests
#
# API_KEY = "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"  # Replace with your OpenRouter API key
# API_URL = "https://openrouter.ai/api/v1/chat/completions"
#
# headers = {
#     "Authorization": f"Bearer {API_KEY}",
#     "Content-Type": "application/json",
#     "HTTP-Referer": "http://localhost",  # Required by OpenRouter
# }
#
# def get_bot_response(topic, stance, history):
#     messages = [
#         {"role": "system", "content": "You are a debate AI bot arguing for or against a topic."},
#         {"role": "user", "content": f"Topic: {topic}\nStance: {stance}\nHistory:\n{history}\nMake your argument."}
#     ]
#     data = {"model": "openai/gpt-3.5-turbo", "messages": messages}
#     response = requests.post(API_URL, headers=headers, json=data)
#     response_json = response.json()
#     return response_json["choices"][0]["message"]["content"]
#
# def main():
#     topic = input("Enter your debate topic: ")
#     stances = ["For", "Against"]
#     bot_stance = stances[0]  # Or randomly pick bot's stance
#     user_stance = stances[1] if bot_stance == stances[0] else stances[0]
#
#     print(f"Bot will argue: {bot_stance}")
#     print(f"You will argue: {user_stance}")
#     history = ""
#
#     while True:
#         bot_arg = get_bot_response(topic, bot_stance, history)
#         print(f"Bot ({bot_stance}): {bot_arg}\n")
#         history += f"Bot ({bot_stance}): {bot_arg}\n"
#
#         user_arg = input(f"Your ({user_stance}) argument (or type 'quit' to exit): ")
#         if user_arg.strip().lower() == "quit":
#             print("Debate ended.")
#             break
#         history += f"User ({user_stance}): {user_arg}\n"
#
# if __name__ == "__main__":
#     main()
