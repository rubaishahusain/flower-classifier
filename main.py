"""
Iris Flower Classification using Decision Tree
Run: python main.py
"""

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree


def train_model():
    iris = load_iris()
    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    matrix = confusion_matrix(y_test, predictions)

    print("\n========== MODEL EVALUATION ==========")
    print(f"Dataset records: {len(X)}")
    print(f"Training records: {len(X_train)}")
    print(f"Testing records: {len(X_test)}")
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print("\nConfusion Matrix:")
    print(matrix)

    return model, iris, matrix


def predict_flower(model, iris):
    print("\n========== IRIS FLOWER PREDICTION ==========")
    print("Enter the flower measurements in centimetres.")

    try:
        sepal_length = float(input("Sepal length (cm): "))
        sepal_width = float(input("Sepal width (cm): "))
        petal_length = float(input("Petal length (cm): "))
        petal_width = float(input("Petal width (cm): "))

        measurements = [[sepal_length, sepal_width, petal_length, petal_width]]
        prediction = model.predict(measurements)[0]
        species = iris.target_names[prediction]

        print("\nPredicted Iris Species:", species.title())

    except ValueError:
        print("\nInvalid input. Please enter numeric measurements.")
    except Exception as error:
        print(f"\nSomething went wrong: {error}")


def show_visualizations(model, iris, matrix):
    answer = input("\nWould you like to view the model graphs? (y/n): ").strip().lower()
    if answer != "y":
        return

    ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=iris.target_names
    ).plot()
    plt.title("Iris Classification - Confusion Matrix")
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(14, 8))
    plot_tree(
        model,
        feature_names=iris.feature_names,
        class_names=iris.target_names,
        filled=True,
        rounded=True
    )
    plt.title("Decision Tree Classifier")
    plt.tight_layout()
    plt.show()


def main():
    model, iris, matrix = train_model()

    while True:
        predict_flower(model, iris)
        again = input("\nPredict another flower? (y/n): ").strip().lower()
        if again != "y":
            break

    show_visualizations(model, iris, matrix)
    print("\nThank you for using Iris Flower Classification!")


if __name__ == "__main__":
    main()
