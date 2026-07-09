import joblib
import pandas as pd
from preprocess import preprocess_data

model = joblib.load("models/model.pkl")

study_hours = int(input("Study Hours: "))
sleep_hours = int(input("Sleep Hours: "))
attendance = int(input("Attendance: "))
previous_marks = int(input("Previous Marks: "))
assignments_completed = int(input("Assignments Completed: "))
internet_usage = int(input("Internet Usage: "))
extra_activities = input("Extra Activities (Yes/No): ")
motivation_level = input("Motivation Level (Low/Medium/High): ")
input_data = pd.DataFrame({
    "StudyHours": [study_hours],
    "SleepHours": [sleep_hours],
    "Attendance": [attendance],
    "PreviousMarks": [previous_marks],
    "AssignmentsCompleted": [assignments_completed],
    "InternetUsage": [internet_usage],
    "ExtraActivities": [extra_activities],
    "MotivationLevel": [motivation_level]
})
input_data = preprocess_data(input_data)

prediction = model.predict(input_data)

print(f"\nPredicted Exam Score:{prediction[0]:.2f}")