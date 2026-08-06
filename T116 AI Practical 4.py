##import numpy as np
##import pandas as pd
##import matplotlib.pyplot as plt
##
### Load Dataset
##dataset = pd.read_csv("iris.csv")
##
##X = dataset.iloc[:, [0, 3]].values
##y = dataset.iloc[:, -1].values
##
### Split Dataset
##from sklearn.model_selection import train_test_split
##
##X_train, X_test, y_train, y_test = train_test_split(
##    X, y,
##    test_size=0.20,
##    random_state=0
##)
##
### Feature Scaling
##from sklearn.preprocessing import StandardScaler
##
##sc = StandardScaler()
##
##X_train = sc.fit_transform(X_train)
##X_test = sc.transform(X_test)
##
### Gaussian Naive Bayes
##from sklearn.naive_bayes import GaussianNB
##
##classifier = GaussianNB()
##classifier.fit(X_train, y_train)
##
### Prediction
##y_pred = classifier.predict(X_test)
##
##print("Predicted Test Results:")
##print(y_pred)
##print("-" * 20)
##
### Accuracy & Confusion Matrix
##from sklearn.metrics import confusion_matrix, accuracy_score
##
##accuracy = accuracy_score(y_test, y_pred)
##print("Model Accuracy :", accuracy * 100, "%")
##print("-" * 20)
##
##cm = confusion_matrix(y_test, y_pred)
##
##print("Confusion Matrix:")
##print(cm)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, roc_curve, auc

print("Libraries Imported")

# Load Dataset
pima_df = pd.read_csv("diabetes.csv")
print("Dataset Loaded")

# Predictor & Target
X = pima_df.drop("Outcome", axis=1)
y = pima_df["Outcome"]

# Feature Scaling
sc = StandardScaler()
X = sc.fit_transform(X)

print("Transformed Data")
print(X)

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=7
)

# Create Model
model = GaussianNB()

# Train Model
model.fit(X_train, y_train)

print("\nModel Trained Successfully")
print(model)

# Prediction
predicted = model.predict(X_test)

print("\nPredicted Values:")
print(predicted)

# Confusion Matrix
cm = confusion_matrix(y_test, predicted)

print("\nConfusion Matrix:")
print(cm)

# Accuracy
accuracy = accuracy_score(y_test, predicted)

print("\nAccuracy: {:.2f}%".format(accuracy * 100))

# Prediction Probability
y_predict_prob = model.predict_proba(X_test)

print("\nPrediction Probabilities:")
print(y_predict_prob)

# ROC Curve
fpr, tpr, thresholds = roc_curve(y_test, y_predict_prob[:, 1])
roc_auc = auc(fpr, tpr)

print("\nROC AUC Score:", roc_auc)

# Plot ROC Curve
plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, label="ROC Curve (AUC = {:.2f})".format(roc_auc))
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Receiver Operating Characteristic (ROC)")
plt.legend(loc="lower right")
plt.grid(True)
plt.show()
