import os
import numpy as np
from skimage.io import imread
from skimage.transform import resize
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import confusion_matrix, classification_report

# prepare data
data_path = os.path.join(".", "dataset", "Rose Dataset")
class_names = os.listdir(data_path)

data = []
labels = []

for i, class_name in enumerate(class_names):
    for filename in os.listdir(os.path.join(data_path, class_name)):
        img_path = os.path.join(data_path, class_name, filename)
        img = imread(img_path)
        resize_img = resize(img, (224, 224))
        data.append(resize_img.flatten())
        labels.append(i)

data = np.array(data)
labels = np.array(labels)
print(f"Data shape: {data.shape}, Labels shape: {labels.shape}")

# train / test split
x_train, x_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, random_state=42, stratify=labels, shuffle=True)
print(f"x_train shape: {x_train.shape}, y_train shape: {y_train.shape}")

# train classifier
from sklearn.svm import SVC
from pickle import dump

clf = SVC()
parameters = {'C': [1.0, 10, 100, 1000], 'kernel': ['rbf'], 'gamma': ['scale', 'auto', 0.001, 0.0001]}
grid_search = GridSearchCV(SVC(probability=True), parameters, cv=5, n_jobs=-1)
grid_search.fit(x_train, y_train)
print("Classifier trained successfully.")

# evaluate classifier
best_estimator = grid_search.best_estimator_
print(f"Best estimator: {best_estimator}")
predictions = best_estimator.predict(x_test)
print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))
print("Classification Report:")
print(classification_report(y_test, predictions))

# save model   
model_path = os.path.join(".", "project", "image classifier", "model_rose.pkl")
dump(best_estimator, open(model_path, 'wb'))