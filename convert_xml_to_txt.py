import os
import xml.etree.ElementTree as ET

# 🧭 Đường dẫn đến thư mục XML và thư mục lưu TXT
xml_folder = r"D:\Project\LOC_PYTHON_OCROP2\data\annotations"
output_folder = r"D:\Project\LOC_PYTHON_OCROP2\data\labels"

# Tạo thư mục labels nếu chưa có
os.makedirs(output_folder, exist_ok=True)

# Lặp qua từng file XML
for xml_file in os.listdir(xml_folder):
    if not xml_file.endswith(".xml"):
        continue

    xml_path = os.path.join(xml_folder, xml_file)
    tree = ET.parse(xml_path)
    root = tree.getroot()

    size = root.find("size")
    w = int(size.find("width").text)
    h = int(size.find("height").text)

    yolo_lines = []

    for obj in root.findall("object"):
        cls = obj.find("name").text
        cls_id = 0  # vì bạn chỉ có 1 lớp "licence"

        xmlbox = obj.find("bndbox")
        xmin = float(xmlbox.find("xmin").text)
        ymin = float(xmlbox.find("ymin").text)
        xmax = float(xmlbox.find("xmax").text)
        ymax = float(xmlbox.find("ymax").text)

        # Chuyển sang YOLO format (tọa độ chuẩn hóa)
        x_center = ((xmin + xmax) / 2) / w
        y_center = ((ymin + ymax) / 2) / h
        width = (xmax - xmin) / w
        height = (ymax - ymin) / h

        yolo_lines.append(f"{cls_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")

    # Ghi ra file TXT tương ứng
    txt_filename = xml_file.replace(".xml", ".txt")
    txt_path = os.path.join(output_folder, txt_filename)

    with open(txt_path, "w") as f:
        f.write("\n".join(yolo_lines))

print("✅ Chuyển đổi hoàn tất! Các file TXT đã được lưu trong thư mục:", output_folder)
