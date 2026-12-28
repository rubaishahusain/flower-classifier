# 🌸 Iris Flower Classification Using Decision Tree

## 📌 Project Overview

Iris Flower Classification is a Machine Learning project that predicts the species of an Iris flower based on four numerical measurements. The project uses a Decision Tree Classifier to classify flowers into three species: Setosa, Versicolor, and Virginica.

The model is developed using Python and Scikit-learn with the built-in Iris dataset.

## 🎯 Objectives

- Understand supervised machine learning and classification.
- Train a Decision Tree Classifier.
- Predict Iris flower species using four measurements.
- Evaluate model performance using accuracy and a confusion matrix.
- Allow users to enter measurements and receive predictions.

## 📊 Dataset

The project uses the Iris dataset, which contains 150 records divided equally among three species.

The four input features are:

| Feature | Description | Unit |
|---|---|---|
| Sepal Length | Length of sepal | cm |
| Sepal Width | Width of sepal | cm |
| Petal Length | Length of petal | cm |
| Petal Width | Width of petal | cm |

**Target Classes:**
- Iris Setosa
- Iris Versicolor
- Iris Virginica

## ⚙️ Technologies Used

- Python
- Scikit-learn
- NumPy
- Matplotlib
- Visual Studio Code

## 🧠 Machine Learning Algorithm

**Decision Tree Classifier**

A Decision Tree is a supervised machine learning algorithm that makes predictions using a series of feature-based conditions. It is used in this project to classify Iris flowers into their respective species.

## ✨ Features

- Loads the Iris dataset.
- Uses four numerical measurements as input.
- Splits the dataset into training and testing sets (80/20).
- Trains a Decision Tree Classifier.
- Calculates model accuracy.
- Displays a confusion matrix.
- Predicts flower species based on user input.
- Visualizes the trained Decision Tree.

## 📂 Project Structure

```text
iris-flower-classification-decision-tree/
│
├── main.py
├── requirements.txt
└── README.md
```

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/iris-flower-classification-decision-tree.git
```

### 2. Navigate to the Project Directory

```bash
cd iris-flower-classification-decision-tree
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Project

```bash
python main.py
```

### 5. Enter Flower Measurements

Enter the following measurements when prompted:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The model will display the predicted Iris flower species.

## 📈 Model Evaluation

The model's performance is evaluated using:

- **Accuracy Score:** Measures the percentage of correct predictions.
- **Confusion Matrix:** Shows correct and incorrect classifications for each species.

The evaluation results are generated when the program runs.

## 🔮 Future Improvements

- Develop a graphical user interface (GUI).
- Add interactive data visualizations.
- Compare Decision Tree performance with other classification algorithms.
- Improve the prediction interface.

## 👩‍💻 Author

**Your Name**

GitHub: [YOUR-USERNAME](https://github.com/YOUR-USERNAME)

## 📜 License

This project is developed for educational purposes as a Machine Learning project.
