import os
import pandas as pd
from PIL import Image

# 🔹 Đường dẫn CSV
csv_file = r"D:\Project\LOC_PYTHON_OCROP2\dataset\labels.csv"

# 🔹 Thư mục chứa ảnh
images_dir = r"D:\Project\LOC_PYTHON_OCROP2\dataset\images"

# 🔹 Thư mục lưu file TXT YOLO
output_folder = r"D:\Project\LOC_PYTHON_OCROP2\dataset\labels"

# Tạo thư mục output nếu chưa có
os.makedirs(output_folder, exist_ok=True)

# Nếu nhiều class, map tên class sang số
class_mapping = {
    "plate": 0,  # ví dụ 1 class tên 'plate'
    # "license": 1, ...
}

# Đọc CSV
df = pd.read_csv(csv_file)

# Lặp qua từng ảnh
for filename in df['filename'].unique():
    img_path = os.path.join(images_dir, filename)
    if not os.path.exists(img_path):
        print(f"⚠️  Không tìm thấy ảnh: {filename}")
        continue

    # Lấy kích thước ảnh
    img = Image.open(img_path)
    w, h = img.size

    # Lọc các bounding box cho ảnh này
    records = df[df['filename'] == filename]

    yolo_lines = []
    for _, row in records.iterrows():
        cls_name = row['class']  # cột class trong CSV
        cls_id = class_mapping.get(cls_name, 0)

        xmin = float(row['xmin'])
        ymin = float(row['ymin'])
        xmax = float(row['xmax'])
        ymax = float(row['ymax'])

        # Chuyển sang YOLO format (normalized)
        x_center = ((xmin + xmax) / 2) / w
        y_center = ((ymin + ymax) / 2) / h
        width = (xmax - xmin) / w
        height = (ymax - ymin) / h

        yolo_lines.append(f"{cls_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")

    # Ghi file TXT
    txt_filename = os.path.splitext(filename)[0] + ".txt"
    txt_path = os.path.join(output_folder, txt_filename)
    with open(txt_path, "w") as f:
        f.write("\n".join(yolo_lines))

print("✅ Chuyển đổi CSV -> YOLO TXT hoàn tất!")
print("Các file TXT đã được lưu trong:", output_folder)
