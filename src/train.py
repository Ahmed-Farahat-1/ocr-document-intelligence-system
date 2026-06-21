import os
import pandas as pd
import cv2
import numpy as np
from PIL import Image
import string
import tensorflow as tf
from tensorflow.keras import layers, models, Input
from tensorflow.keras.applications import VGG16

train_img_path = r'g:\Projects Ai\Portfolio_Production\01_Selected_Projects\OCR\Original\train_v2\train'
train_csv_path = r'g:\Projects Ai\Portfolio_Production\01_Selected_Projects\OCR\Original\CSV\written_name_train_v2.csv'

# If the path doesn't exist, maybe it's in the root CSV directory
if not os.path.exists(train_csv_path):
    train_csv_path = r'g:\Projects Ai\Portfolio_Production\01_Selected_Projects\OCR\Original\CSV\written_name_train.csv'

print("Loading CSV...")
train_csv = pd.read_csv(train_csv_path)
train_csv = train_csv.dropna()
# Train on a small subset for demonstration to get the .h5 quickly
train_csv = train_csv.sample(n=100, random_state=42)

def preprocess(image_path, target_size=(300, 50)):
    try:
        img = Image.open(image_path)
        img = img.resize(target_size)
        img_a = np.array(img) / 255.0
        if img_a.shape[0] == 50:
            img_a = np.transpose(img_a, (1, 0, 2))
        if len(img_a.shape) == 2: # Grayscale
            img_a = np.stack((img_a,)*3, axis=-1)
        return img_a
    except Exception as e:
        return np.zeros((300, 50, 3))

print("Loading images...")
train_image_data = []
train_labels = []
for i, r in train_csv.iterrows():
    img_name = r['FILENAME']
    label = str(r['IDENTITY'])
    image_path = os.path.join(train_img_path, img_name)
    if os.path.exists(image_path):
        image = preprocess(image_path)
        train_image_data.append(image)
        train_labels.append(label)

X_train = np.array(train_image_data)

# Create char to int
characters = list(string.ascii_uppercase + string.ascii_lowercase + " -'")
char_to_int = {char: i for i, char in enumerate(characters)}
num_classes = len(characters) + 1 # +1 for unknown
max_sequence_length = 10

def encode_labels(labels, char_to_int, max_length):
    encoded_labels = []
    for label in labels:
        encoded_label = [char_to_int.get(char, num_classes-1) for char in label[:max_length]]
        encoded_labels.append(encoded_label)
    encoded_labels = tf.keras.preprocessing.sequence.pad_sequences(encoded_labels, maxlen=max_length, padding='post', value=num_classes-1)
    return np.array(encoded_labels)

y_train_encoded = encode_labels(train_labels, char_to_int, max_sequence_length)

# Convert to list of outputs for the naive dense architecture
train_outputs = [tf.keras.utils.to_categorical(y_train_encoded[:, i], num_classes=num_classes) for i in range(max_sequence_length)]

print("Building model...")
input_layer = Input(shape=(300, 50, 3))
vgg = VGG16(weights='imagenet', include_top=False, input_tensor=input_layer)
for layer in vgg.layers:
    layer.trainable = False

x = layers.Flatten()(vgg.output)
x = layers.Dense(128, activation='relu')(x)

outputs = []
for _ in range(max_sequence_length):
    outputs.append(layers.Dense(num_classes, activation='softmax')(x))

model = models.Model(inputs=input_layer, outputs=outputs)
model.compile(optimizer='adam', loss='categorical_crossentropy')

print("Training model...")
model.fit(X_train, train_outputs, epochs=1, batch_size=16)

os.makedirs(r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\models', exist_ok=True)
model.save(r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\models\best_model.h5')
print("Model saved successfully.")
