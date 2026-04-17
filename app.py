from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

number = random.randint(1, 100)
attempts = 7
score = 100

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/guess", methods=["POST"])
def guess():
    global number, attempts, score
    
    user_guess = int(request.json["guess"])

    if user_guess == number:
        return jsonify({"message": "🎉 Correct!", "score": score, "game_over": True})
    
    elif user_guess > number:
        msg = "📉 Too high!"
    else:
        msg = "📈 Too low!"
    
    attempts -= 1
    score -= 10

    if attempts == 0:
        result = f"❌ Game Over! Number was {number}"
        number = random.randint(1, 100)
        attempts = 7
        score = 100
        return jsonify({"message": result, "game_over": True})

    return jsonify({
        "message": msg,
        "attempts": attempts,
        "score": score,
        "game_over": False
    })

if __name__ == "__main__":
      app.run(debug=True, host="0.0.0.0", port=5000)