import pickle
from img2vec_pytorch import Img2Vec
from PIL import Image

img2vec = Img2Vec()
img_path = r".\dataset\weather dataset split\test\cloudy\cloudy2.jpg"
model_path = r".\project\weather classifier\weather_model.pkl"

img = Image.open(img_path).convert("RGB")
features = img2vec.get_vec(img)

model = pickle.load(open(model_path, 'rb'))
predict = model.predict([features])
print(predict)