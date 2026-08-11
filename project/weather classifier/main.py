from img2vec_pytorch import Img2Vec
import pickle
import os
from PIL import Image
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Prepare data
train_path = r".\dataset\weather dataset split\train"
val_path = r".\dataset\weather dataset split\val"
test_path = r".\dataset\weather dataset split\test"

img2vec = Img2Vec()
data = {}

for j, dir_ in enumerate([train_path, val_path, test_path]) :
    features = []
    labels = []
    for category in os.listdir(dir_) :
        for img_ in os.listdir(os.path.join(dir_, category)) :
            img_path = os.path.join(dir_, category, img_)
            img = Image.open(img_path).convert("RGB")

            img_features = img2vec.get_vec(img)
            features.append(img_features)
            labels.append(category)

    data[["train_features", "val_features", "test_features"][j]] = features
    data[["train_labels", "val_labels", "test_labels"][j]] = labels

dummy1 = data["val_features"].copy()
dummy2 = data["val_labels"].copy()
dummy1.extend(data["test_features"])
dummy2.extend(data["test_labels"])
data["val_test_features"] = dummy1
data["val_test_labels"] = dummy2

# train
rf = RandomForestClassifier()
rf.fit(data["train_features"], data['train_labels'])

# test
y_pred = rf.predict(data["val_test_features"])
print(classification_report(data["val_test_labels"], y_pred))

# save model
model_path = os.path.join(".", "project", "weather classifier", "weather_model.pkl")
pickle.dump(rf, open(model_path, "wb"))
