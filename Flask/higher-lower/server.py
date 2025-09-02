from flask import Flask
import random

app = Flask(__name__)

def generate():
    number = random.randint(0, 9)
    return number

number = generate()

@app.route("/")
def home():
    return f'''
        <h1>Guess a number...</h1> 
        <img src="https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExanhnMm05b2NtM3V2ajlhcHl5aGF0cWt4YTluYzlucTMxaHU2OGJjaCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/fvjBHSTYMcE1fKcrP9/giphy.gif">
    '''

@app.route("/<int:guessed_number>")
def guess(guessed_number):
    result = compare(guessed_number, number)
    return f'''
        <p>{result}</p>
    '''

def compare(guessed_number, number):
    if guessed_number < number:
        return "low"
    elif guessed_number > number:
        return "high"
    else:
        return "correct"


if __name__ == "__main__":
    app.run(debug=True)
