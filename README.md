# 🎓 Student Performance Predictor

## 📌 Overview

Student Performance Predictor is a Machine Learning project that predicts a student's exam score based on study habits and academic factors.

The project demonstrates a complete machine learning workflow, from data preprocessing and model training to evaluation, model comparison, and deployment through a Streamlit web application.

---

## 🚀 Features

* Predicts exam scores using Machine Learning
* Data preprocessing for categorical features
* Linear Regression model training
* Model evaluation using:

  * MAE
  * MSE
  * RMSE
  * R² Score
* Comparison of multiple machine learning models
* Interactive Streamlit web application
* Saved trained model using Joblib

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib
* Streamlit

---

## 📁 Project Structure

```text
student_predictor/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   └── students.csv
│
├── models/
│   └── model.pkl
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── compare_models.py
```

---

## ⚙️ Installation

Clone the repository:

```bash
https://github.com/tarah7/Student-Performance-Predictor.git
```

Move into the project directory:

```bash
cd student_predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

---

## 📊 Machine Learning Workflow

1. Load dataset
2. Preprocess categorical features
3. Split training and testing data
4. Train Linear Regression model
5. Evaluate performance
6. Compare with Decision Tree and Random Forest
7. Save the trained model
8. Load the model for predictions
9. Predict exam scores through the Streamlit web application

---

## 📈 Model Comparison

Three regression algorithms were evaluated:

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor

Linear Regression achieved the best overall performance on this dataset and was selected as the final model.

---

## 👩‍💻 purpose

Developed as a machine learning learning project using Python and Scikit-learn.
