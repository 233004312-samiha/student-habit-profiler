
# Model Card: Student Habit Profiler

## 1. Model Overview

**Project Name:** Student Habit Profiler

**Model Type:** Supervised Machine Learning – Regression

**Selected Algorithm:** Ridge Regression

**Purpose:**

The model predicts a student's GPA based on five daily lifestyle habits:

- Study hours
- Sleep hours
- Physical activity hours
- Social hours
- Extracurricular hours

**Output:**

A numerical GPA prediction on the dataset's 0–4 scale.

**Saved Model File:** `ridge_gpa_pipeline.joblib`

**Model Format:** Joblib

**Preprocessing:** StandardScaler included in the saved pipeline.

## 2. Dataset Information

**Dataset Name:** Student Lifestyle Dataset

**Source:** Kaggle

**Dataset File:** `student_lifestyle_dataset.csv`

**Number of Records:** 2,000 students

**Number of Columns:** 8

**Target Variable:** `GPA`

**Input Features:**

- `Study_Hours_Per_Day`
- `Sleep_Hours_Per_Day`
- `Physical_Activity_Hours_Per_Day`
- `Social_Hours_Per_Day`
- `Extracurricular_Hours_Per_Day`

**Data Quality:**

The dataset contains no missing values, no duplicate complete records, and no duplicate student IDs. All 2,000 records were confirmed to have daily activity totals approximately equal to 24 hours. A small floating-point precision difference was observed in some calculated totals, but no records were removed because of it.

## 3. Data Preparation

The dataset was prepared before model training using the following steps:

1. Selected five lifestyle variables as input features (X).
2. Selected `GPA` as the target variable (y).
3. Checked for missing values and duplicate records.
4. Split the dataset into training and testing sets using an 80:20 ratio.
5. Used Scikit-learn Pipelines with StandardScaler for Ridge Regression and Linear Regression. The scaler was fitted using training data only and then applied to the corresponding validation or testing data to prevent data leakage.

**Training Set:** 1,600 records

**Testing Set:** 400 records

**Random State:** 42

## 4. Model Selection

Four regression models were compared:

1. Dummy Regressor
2. Linear Regression
3. Ridge Regression
4. Random Forest Regressor

Five-fold cross-validation was performed using the training data, with Mean Absolute Error (MAE) as the evaluation metric.

**Cross-Validation Results:**

| Model | Average MAE |
|---|---:|
| Ridge Regression | 0.159668 |
| Linear Regression | 0.159669 |
| Random Forest Regressor | 0.168505 |
| Dummy Regressor | 0.242497 |

**Selected Model:** Ridge Regression

Ridge Regression was selected because it achieved the lowest average MAE among the compared models. However, its result was almost identical to Linear Regression.

## 5. Model Performance

The selected Ridge Regression model was evaluated using the separate testing set of 400 records.

**Evaluation Metrics:**

| Metric | Ridge Regression | Dummy Regressor |
|---|---:|---:|
| MAE | 0.1639 | 0.2474 |
| RMSE | 0.2051 | 0.3056 |
| R² Score | 0.5495 | -0.0003 |

**Performance Interpretation:**

- The Ridge Regression model achieved an MAE of 0.1639 GPA points.
- Its RMSE was 0.2051.
- Its R² score was 0.5495, indicating that it explained approximately 54.95% of the variation in GPA in the testing set.
- The Ridge Regression model performed better than the Dummy Regressor baseline on all three metrics.

The results indicate that the model learned useful relationships between lifestyle habits and GPA, although its predictions are not perfectly accurate.

### Fresh-Data Evaluation

After evaluating the model on the original test set, an additional evaluation was conducted using newly collected survey responses.

A total of 31 responses were collected through Google Forms. One response was excluded because the reported daily hours across the five lifestyle categories added up to 27 hours, exceeding the 24 hours available in a day. Therefore, 30 responses were used for fresh-data evaluation.

The respondents' self-reported cumulative CGPA was used as the actual target value, following the instructor's direction to treat CGPA as GPA for this evaluation.

The trained Ridge Regression pipeline was evaluated without retraining or changing its parameters.

**Fresh-data evaluation results:**

| Metric | Result |
|---|---:|
| Number of evaluated responses | 30 |
| MAE | 0.7755 |
| RMSE | 0.8796 |
| R² Score | -2.5355 |
| Average signed prediction error | -0.7464 |

**Prediction bias analysis:**

- Underpredictions: 28
- Overpredictions: 2
- Exact predictions: 0

The average signed prediction error was calculated as predicted GPA minus actual reported CGPA. The negative average signed prediction error indicates that the model generally predicted lower GPA values than the actual reported CGPA values.

The fresh-data performance was substantially weaker than the performance on the original test set. The fresh-data MAE was 0.7755, compared with 0.1639 on the original test set.

One possible contributing factor is the difference in input distributions. In the original dataset, study hours ranged from 5 to 10 hours per day, whereas the fresh survey responses included values from 0 to 6 hours. Additionally, the original dataset's five lifestyle variables accounted for approximately 24 hours per day, while the fresh survey responses did not follow the same pattern.

Another limitation is that the original dataset uses GPA as its target, whereas the fresh survey collected self-reported cumulative CGPA. CGPA was treated as GPA for this evaluation according to the instructor's direction.

These differences may have contributed to the weaker fresh-data performance, but the evaluation does not establish a single definitive cause. The results indicate that the model's generalization to the fresh survey sample is limited.

## 6. Model Limitations

- The model was trained using the Student Lifestyle Dataset and may not generalize equally well to students from different universities or academic backgrounds.
- The model identifies statistical relationships, not cause-and-effect relationships.
- The five lifestyle features always add up to approximately 24 hours per day in the original dataset. Therefore, changes in one activity are related to changes in other activities.
- The model may be less accurate when predicting students with unusually high or low GPA values.
- The original dataset uses GPA as its target variable, whereas the fresh survey collected self-reported cumulative CGPA. For the fresh-data evaluation, CGPA was treated as GPA according to the instructor's direction. This difference in target measurement remains a limitation when comparing the two evaluation results.
- The model should be used for educational exploration, not as a guarantee of academic performance.

### Limitations Identified During Fresh-Data Evaluation

The model showed substantially weaker performance on the fresh survey data than on the original test set. The fresh-data MAE was 0.7755, compared with 0.1639 on the original test set.

The model also showed a tendency to underpredict the respondents' reported CGPA. Out of 30 evaluated responses, 28 were underpredictions and 2 were overpredictions.

The fresh survey data differed from the original training data in its feature distributions. In particular, many respondents reported study hours below the minimum value represented in the original training dataset.

The original dataset's five lifestyle-hour variables also accounted for approximately 24 hours per day, whereas the fresh survey responses did not follow the same pattern.

The 30 fresh responses came from a small voluntary survey sample and may not represent the wider student population. Therefore, the fresh-data results should not be generalized to all university students.

These differences may limit the model's ability to generalize to students whose lifestyle patterns differ from those represented in the training dataset. The fresh-data evaluation was based on only 30 responses, so its results should be interpreted with this sample-size limitation in mind.

## 7. Intended Use and Ethical Considerations

**Intended Use:**

The Student Habit Profiler is designed for educational purposes. It demonstrates how machine learning can explore relationships between students' daily lifestyle habits and GPA.

**Not Intended For:**

- Making admission or scholarship decisions.
- Judging a student's intelligence or academic ability.
- Guaranteeing future academic performance.
- Making high-stakes decisions about students.

**Ethical Considerations:**

Predictions should be treated as estimates, not facts. Students should not be judged or disadvantaged based on the model's output. Personal data collected through the Google Form should be handled responsibly and kept confidential.
