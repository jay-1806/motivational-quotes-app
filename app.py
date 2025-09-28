from flask import Flask
import random

app = Flask(__name__)

quotes = [
    # "Keep going!",
    # "You can do it!",
    # "Every step counts!",
    # "Believe in yourself!",
    # "Success is near!",
    "Stay positive!",
    "Make it happen!",      
    "Dream big!",
    "Never give up!",
    "Stay focused!"
]

@app.route('/')
def home():
    return f"<h1>{random.choice(quotes)}</h1>"

if __name__ == '__main__':
    app.run(debug=True)
