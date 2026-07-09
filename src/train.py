import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
df=pd.read_csv("data/students.csv")
df["ExtraActivities"]=df["ExtraActivities"].map({
    "Yes":1,
    "No":0
})
df["MotivationLevel"]=df["MotivationLevel"].map({
    "Low":0,
    "Medium":1,
    "High":2
})
X=df.drop(columns=["ExamScore"])
y=df["ExamScore"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(y_test)