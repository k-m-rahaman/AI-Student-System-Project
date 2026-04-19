from flask import Flask, render_template, request
import pandas as pd
from model import train_model
import webbrowser
import csv
import os

app = Flask(__name__)
model = train_model()

FILE = "students.csv"

# Create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "StudyHours", "Attendance", "Result", "Grade", "Suggestion"])

# Grade logic
def get_grade(study, attendance):
    if study >= 7 and attendance >= 85:
        return "A"
    elif study >= 5 and attendance >= 75:
        return "B"
    elif study >= 3:
        return "C"
    else:
        return "Fail"

# Suggestion logic
def get_suggestion(study, attendance):
    if study < 4:
        return "Increase study hours"
    elif attendance < 70:
        return "Improve attendance"
    else:
        return "Good performance"

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    grade = None
    suggestion = None

    if request.method == "POST":
        name = request.form["name"]
        study = int(request.form["study"])
        attendance = int(request.form["attendance"])

        input_data = pd.DataFrame([[study, attendance]], columns=["study_hours", "attendance"])
        prediction = model.predict(input_data)[0]

        result = "Pass" if prediction == 1 else "Fail"
        grade = get_grade(study, attendance)
        suggestion = get_suggestion(study, attendance)

        # Save data
        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, study, attendance, result, grade, suggestion])

    return render_template("index.html", result=result, grade=grade, suggestion=suggestion)


@app.route("/students")
def students():
    data = []
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                data.append(row)
    except:
        pass

    return render_template("students.html", data=data)


if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)