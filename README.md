# Student Habit Profiler

**Analysing Daily Habits, Stress and CGPA and Predicting CGPA with a Django Web Application**

## 1. Project Overview

Student Habit Profiler is a Django-based web application that explores the relationship between students' daily lifestyle habits and academic performance.

The project uses data analysis and machine learning to predict students' GPA based on five daily habit variables. It also provides an interactive dashboard for exploring the dataset and allows registered users to generate and view their own predictions.

## 2. Project Objectives

- Analyse the relationship between daily lifestyle habits and academic performance.
- Explore the distribution of students' GPA and stress levels.
- Train and evaluate a machine learning regression model.
- Predict GPA based on five daily habit inputs.
- Provide interactive data visualisations through a Django web application.
- Store prediction history separately for each registered user.
- Evaluate the trained model using newly collected survey responses.

## 3. Technologies Used

- **Programming Language:** Python
- **Web Framework:** Django
- **Machine Learning:** Scikit-learn
- **Data Analysis:** Pandas, NumPy
- **Visualisation:** Matplotlib, Seaborn, Plotly
- **Database:** SQLite
- **Model Storage:** Joblib
- **Development Environment:** Visual Studio Code, Jupyter Notebook
- **Version Control:** Git and GitHub

## 4. Dataset Information

The original dataset is the Student Lifestyle Dataset, obtained from Kaggle.

**Dataset:** Student Lifestyle Dataset  
**Source:** https://www.kaggle.com/datasets/steve1215rogg/student-lifestyle-dataset

- Total records: 2,000
- Total columns: 8
- Target variable: GPA
- Missing values: 0
- Duplicate records: 0

### Input Features

The model uses five lifestyle variables:

1. Study Hours Per Day
2. Sleep Hours Per Day
3. Physical Activity Hours Per Day
4. Social Hours Per Day
5. Extracurricular Hours Per Day

The target variable is GPA, measured on a 0–4 scale.

## 5. Machine Learning Model

Four regression algorithms were compared:

- Dummy Regressor
- Linear Regression
- Ridge Regression
- Random Forest Regressor

Ridge Regression was selected based on its cross-validation performance.

The saved machine learning pipeline includes StandardScaler and Ridge Regression.

**Model file:** `models/ridge_gpa_pipeline.joblib`

### Original Test Performance

The model was evaluated using 400 separate test records.

| Metric | Ridge Regression |
|---|---:|
| MAE | 0.1639 |
| RMSE | 0.2051 |
| R² Score | 0.5495 |

### Fresh-Data Evaluation

The model was additionally evaluated using 30 valid responses from a newly conducted voluntary Google Form survey.

| Metric | Result |
|---|---:|
| Evaluated responses | 30 |
| MAE | 0.7755 |
| RMSE | 0.8796 |
| R² Score | -2.5355 |

The fresh-data results were substantially weaker than the original test results. Differences in lifestyle-hour distributions, the small voluntary sample, and the use of self-reported CGPA instead of the original dataset's GPA are important limitations.

The model was evaluated on the fresh data without retraining.

## 6. Web Application Features

### User Authentication
- Student registration
- User login and logout
- Separate student and admin roles

### GPA Prediction
- Input form for five daily lifestyle habits
- Input validation
- GPA prediction using the trained Ridge Regression model
- Warnings when inputs fall outside the original training feature ranges

### Prediction History
- Stores predictions in the database
- Displays each user's own prediction history
- Search by model version
- Filter by minimum and maximum predicted GPA
- Filter by prediction date

### Interactive Analysis Dashboard
- Study Hours vs GPA scatter plot
- GPA distribution across stress levels
- Stress-level filtering
- Interactive Plotly visualisations using data from the Django database

### Admin Features
- Django administration panel
- Dataset record management
- Prediction record management
- User and role management

## 7. Project Structure

```text
student-habit-profiler/
│
├── accounts/
├── analysis/
├── predictor/
├── student_habit_profiler/
│
├── data/
│   └── raw/
│
├── models/
│   ├── ridge_gpa_pipeline.joblib
│   └── MODEL_CARD.md
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_data_preprocessing.ipynb
│   └── 04_fresh_data_evaluation.ipynb
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Installation and Setup

### Prerequisites

- Python installed
- Git installed
- Visual Studio Code or another code editor

### Step 1: Clone the Repository

```bash
git clone https://github.com/233004312-samiha/student-habit-profiler.git
cd student-habit-profiler
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 5: Import the Dataset

Ensure the original Kaggle CSV file is placed at:

```text
data/raw/student_lifestyle_dataset.csv
```

Then run:

```bash
python manage.py import_dataset
```

### Step 6: Create an Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your own administrator account.

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## 9. Application URLs

| Page | URL |
|---|---|
| Student Registration | `/accounts/register/` |
| Login | `/accounts/login/` |
| Prediction Page | `/predictor/predict/` |
| Prediction History | `/predictor/history/` |
| Analysis Dashboard | `/analysis/dashboard/` |
| Admin Dashboard | `/accounts/admin-dashboard/` |
| Django Admin | `/admin/` |

## 10. Model Limitations and Responsible Use

The model identifies statistical relationships between lifestyle habits and GPA. It does not establish cause-and-effect relationships.

Its performance on the fresh survey data was substantially weaker than on the original test dataset. Therefore, predictions should be treated as estimates rather than guaranteed academic outcomes.

This application is intended for educational and exploratory purposes only. It should not be used to make admission, scholarship, or other high-stakes decisions about students.

## 11. Author

**Developed as an academic project for CSE466 – Python Based Project Development.**

East Delta University  
Department of Computer Science and Engineering


