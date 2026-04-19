import csv
import pandas as pd
import matplotlib.pyplot as plt
from model import train_model

model = train_model()
FILE = "students.csv"

def get_grade(study, attendance):
    if study >= 7 and attendance >= 85:
        return "A"
    elif study >= 5 and attendance >= 75:
        return "B"
    elif study >= 3:
        return "C"
    else:
        return "Fail"

def get_suggestion(study, attendance):
    if study < 4:
        return "Increase study hours"
    elif attendance < 70:
        return "Improve attendance"
    else:
        return "Good performance"

def add_student():
    name = input("Enter Name: ")
    study = int(input("Study Hours: "))
    attendance = int(input("Attendance (%): "))

    input_data = pd.DataFrame([[study, attendance]], columns=["study_hours", "attendance"])
    prediction = model.predict(input_data)[0]

    result = "Pass" if prediction == 1 else "Fail"
    grade = get_grade(study, attendance)
    suggestion = get_suggestion(study, attendance)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, study, attendance, result, grade, suggestion])

    print(f"\nPrediction: {result}")
    print(f"Grade: {grade}")
    print(f"Suggestion: {suggestion}")

def show_students():
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except:
        print("No data found")

def analyze_data():
    df = pd.read_csv(FILE)
    print("\nAverage Study Hours:", df["StudyHours"].mean())
    print("Average Attendance:", df["Attendance"].mean())

def show_graph():
    df = pd.read_csv(FILE)
    df.plot(x="Name", y="StudyHours", kind="bar")
    plt.title("Student Study Hours")
    plt.show()

while True:
    print("\n1.Add Student 2.Show Data 3.Analysis 4.Graph 5.Exit")
    ch = input("Choice: ")

    if ch == '1':
        add_student()
    elif ch == '2':
        show_students()
    elif ch == '3':
        analyze_data()
    elif ch == '4':
        show_graph()
    elif ch == '5':
        break
    else:
        print("Invalid")