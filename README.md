# Iris Flower Classification using Decision Tree

## Project Overview
This Python machine-learning project predicts an Iris flower species using four measurements:
- Sepal length (cm)
- Sepal width (cm)
- Petal length (cm)
- Petal width (cm)

The model uses Scikit-learn's built-in Iris dataset and a Decision Tree Classifier to predict Setosa, Versicolor, or Virginica.

## Requirements
- Python 3.9 or later
- scikit-learn
- matplotlib

## Setup
1. Open this project folder in VS Code.
2. Open the terminal in this folder.
3. (Optional) Create and activate a virtual environment.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run
```bash
python main.py
```

Enter the four flower measurements in centimetres when prompted. The program displays the predicted species and model evaluation results. You can also choose to display the confusion matrix and decision tree graphs.

## Project Structure
```text
iris_flower_classification/
├── main.py
├── requirements.txt
└── README.md
```

## Machine Learning Workflow
1. Load the Iris dataset.
2. Select the four measurement features and species labels.
3. Split the data into 80% training and 20% testing subsets.
4. Train a Decision Tree Classifier.
5. Evaluate predictions using accuracy and a confusion matrix.
6. Accept new measurements and predict the flower species.

The train/test split uses stratification and a fixed random state so the experiment is repeatable. The reported accuracy is calculated when the program runs.
