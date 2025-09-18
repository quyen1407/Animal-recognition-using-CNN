import os

# Mapping Ý -> Anh
translate = {
    "cane": "dog",
    "cavallo": "horse",
    "elefante": "elephant",
    "farfalla": "butterfly",
    "gallina": "chicken",
    "gatto": "cat",
    "mucca": "cow",
    "pecora": "sheep",
    "ragno": "spider",
    "scoiattolo": "squirrel"
}

# Đường dẫn tới thư mục chứa ảnh gốc
base_dir = os.path.join("data", "raw", "dataset", "raw-img")

# Duyệt qua các thư mục con
for folder in os.listdir(base_dir):
    folder_path = os.path.join(base_dir, folder)
    if os.path.isdir(folder_path) and folder in translate:
        new_name = translate[folder]
        new_path = os.path.join(base_dir, new_name)
        print(f"Đổi: {folder}  →  {new_name}")
        os.rename(folder_path, new_path)

print("✅ Đổi tên thư mục hoàn tất!")
