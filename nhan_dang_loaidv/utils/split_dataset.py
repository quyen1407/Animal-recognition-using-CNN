import os
import shutil
import random

INPUT_DIR = "data/processed/animals10_subset"
OUTPUT_DIR = "data/processed/animals10_split"

train_ratio = 0.7
val_ratio = 0.15
test_ratio = 0.15

def split_dataset():
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)  # Xóa thư mục cũ để tránh lộn xộn
    os.makedirs(OUTPUT_DIR)

    for split in ["train", "val", "test"]:
        os.makedirs(os.path.join(OUTPUT_DIR, split), exist_ok=True)

    # Duyệt từng loài
    for cls in os.listdir(INPUT_DIR):
        cls_path = os.path.join(INPUT_DIR, cls)
        if not os.path.isdir(cls_path):
            continue

        images = os.listdir(cls_path)
        random.shuffle(images)

        n_total = len(images)
        n_train = int(train_ratio * n_total)
        n_val = int(val_ratio * n_total)

        train_imgs = images[:n_train]
        val_imgs = images[n_train:n_train + n_val]
        test_imgs = images[n_train + n_val:]

        for split_name, split_imgs in zip(
            ["train", "val", "test"], [train_imgs, val_imgs, test_imgs]
        ):
            split_dir = os.path.join(OUTPUT_DIR, split_name, cls)
            os.makedirs(split_dir, exist_ok=True)

            for img in split_imgs:
                src = os.path.join(cls_path, img)
                dst = os.path.join(split_dir, img)
                shutil.copy(src, dst)

        print(f"{cls}: train={len(train_imgs)}, val={len(val_imgs)}, test={len(test_imgs)}")

if __name__ == "__main__":
    split_dataset()
    print("✅ Dataset đã chia thành train/val/test!")
