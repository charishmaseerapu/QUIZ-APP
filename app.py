from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secretkey123"

# Quiz Data
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "London", "Berlin", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "Java", "HTML", "All of the above"],
        "answer": "All of the above"
    },
    {
        "question": "Who developed Flask?",
        "options": ["Django Team", "Armin Ronacher", "Guido van Rossum", "Elon Musk"],
        "answer": "Armin Ronacher"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Jupiter", "Venus"],
        "answer": "Mars"
    },
    {
        "question": "What is the largest ocean in the world?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean"],
        "answer": "Pacific Ocean"
    },
    {
        "question": "Which company created the iPhone?",
        "options": ["Samsung", "Google", "Apple", "Microsoft"],
        "answer": "Apple"
    },
    {
        "question": "Which data structure uses FIFO (First In First Out)?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": "Queue"
    },
    {
        "question": "Which HTML tag is used to create a hyperlink?",
        "options": ["<a>", "<link>", "<href>", "<h1>"],
        "answer": "<a>"
    },
    {
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["China", "Japan", "Thailand", "South Korea"],
        "answer": "Japan"
    }

]

@app.route("/")
def index():
    session.clear()
    session["score"] = 0
    session["q_index"] = 0
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "q_index" not in session:
        return redirect(url_for("index"))

    q_index = session["q_index"]

    if request.method == "POST":
        selected = request.form.get("option")

        if selected and selected == questions[q_index]["answer"]:
            session["score"] += 1

        session["q_index"] += 1
        return redirect(url_for("quiz"))

    if q_index >= len(questions):
        return redirect(url_for("result"))

    return render_template(
        "quiz.html",
        question=questions[q_index],
        q_num=q_index + 1,
        total=len(questions)
    )

@app.route("/result")
def result():
    if "score" not in session:
        return redirect(url_for("index"))

    return render_template(
        "result.html",
        score=session["score"],
        total=len(questions)
    )

if __name__ == "__main__":
    app.run(debug=True)