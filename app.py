from flask import Flask, render_template, request

app = Flask(__name__)

questions_and_answers = {
    "Does the college have a football team?": "Yes, the college has a football team and participates in intercollegiate athletics.",
    "Does it offer a Computer Science major?": "Yes, the college offers a Computer Science major.",
    "What is the in-state tuition?": "The in-state tuition varies depending on the program and academic year.",
    "Does it provide on-campus housing?": "Yes, the college provides on-campus housing."
}

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    selected_question = ""

    first_name = ""
    last_name = ""
    email = ""

    if request.method == "POST":
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        selected_question = request.form.get("question")

        if selected_question in questions_and_answers:
            answer = questions_and_answers[selected_question]

    return render_template(
        "index.html",
        questions=questions_and_answers.keys(),
        answer=answer,
        selected_question=selected_question,
        first_name=first_name,
        last_name=last_name,
        email=email,
        creator_first_name="Gamana",
        creator_last_name="Mudhagouni",
        creator_email="mudhagga@mail.uc.edu"
    )

if __name__ == "__main__":
    app.run(debug=True)