import os
import random
import shutil

# Thư mục gốc chứa dữ liệu
input_dir = "data/raw/dataset/raw-img"
# Thư mục mới để lưu subset 8000 ảnh
output_dir = "data/processed/animals10_subset"

# Số ảnh muốn lấy cho mỗi loài
num_images_per_class = 800  

# Tạo thư mục output
os.makedirs(output_dir, exist_ok=True)

for cls in os.listdir(input_dir):
    cls_path = os.path.join(input_dir, cls)
    if not os.path.isdir(cls_path):
        continue
    
    # Lấy danh sách ảnh
    images = os.listdir(cls_path)
    random.shuffle(images)  # shuffle để đa dạng góc nhìn
    
    # Chọn ngẫu nhiên
    selected = images[:num_images_per_class]
    
    # Copy ảnh sang subset
    dest_cls_path = os.path.join(output_dir, cls)
    os.makedirs(dest_cls_path, exist_ok=True)
    
    for img in selected:
        src = os.path.join(cls_path, img)
        dst = os.path.join(dest_cls_path, img)
        shutil.copy(src, dst)
    
    print(f"✅ {cls}: {len(selected)} ảnh được chọn")

print(" Hoàn tất! Subset đã được lưu trong:", output_dir)
