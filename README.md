# Titanic Survival Prediction

## Project Overview
This project is part of the CodSoft Data Science Internship (Task 1).

The objective is to predict whether a passenger survived the Titanic disaster using passenger information such as age, gender, passenger class, fare, and embarkation port.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

## Dataset
The Titanic dataset contains passenger information, including:
- Passenger class
- Age
- Gender
- Ticket fare
- Number of siblings and spouses aboard
- Number of parents and children aboard
- Port of embarkation
- Survival status

## Project Workflow
1. Data loading and exploration
2. Data visualization
3. Handling missing values
4. Feature selection and encoding
5. Training and testing data split
6. Logistic Regression model training
7. Model evaluation
8. Saving the trained model
9. Making predictions using a Python program

## Model Performance
- Algorithm: Logistic Regression
- Accuracy: 80.45%
- Training/testing split: 80% / 20%

## Project Structure

```text
CODSOFT_TASK1_TITANIC/
│
├── data/
│   └── train.csv
│
├── notebooks/
│   └── titanic_analysis.ipynb
│
├── models/
│   └── titanic_model.pkl
│
├── outputs/
│   └── Visualization images
│
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the prediction program:

```bash
python main.py
```

4. Enter the passenger details when prompted.

## Conclusion
A Logistic Regression model was developed to predict Titanic passenger survival. The model achieved an accuracy of approximately 80.45% on the test dataset.

This project demonstrates basic data science techniques, data preprocessing, visualization, classification, and model evaluation.