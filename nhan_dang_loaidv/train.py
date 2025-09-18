import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

# Đường dẫn dataset đã chia
train_dir = "data/processed/animals10_split/train"
val_dir = "data/processed/animals10_split/val"
test_dir = "data/processed/animals10_split/test"

# Cấu hình ảnh
IMG_SIZE = (128, 128)
BATCH_SIZE = 32

# Tạo generator
datagen = ImageDataGenerator(rescale=1./255)

train_gen = datagen.flow_from_directory(train_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE, class_mode="categorical")
val_gen   = datagen.flow_from_directory(val_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE, class_mode="categorical")
test_gen  = datagen.flow_from_directory(test_dir, target_size=IMG_SIZE, batch_size=BATCH_SIZE, class_mode="categorical")

# Xây dựng model
model = Sequential([
    Conv2D(32, (3,3), activation="relu", input_shape=(128,128,3)),
    MaxPooling2D(2,2),
    Conv2D(64, (3,3), activation="relu"),
    MaxPooling2D(2,2),
    Flatten(),
    Dense(128, activation="relu"),
    Dropout(0.5),
    Dense(10, activation="softmax")  # 10 loài
])

model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])

# Huấn luyện
history = model.fit(train_gen, validation_data=val_gen, epochs=10)

# Đánh giá trên test
loss, acc = model.evaluate(test_gen)
print(f" Test accuracy: {acc:.2f}")

# Lưu model
model.save("models/animal_classifier.h5")
