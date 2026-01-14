from fpdf import FPDF
import os
import sys
from PIL import Image  # 需要导入Pillow库获取图片原始尺寸

# 创建PDF对象（A4纵向）
pdf = FPDF(orientation='P', unit='mm', format='A4')
pdf.set_margins(left=10, top=10, right=10)
pdf.add_page()  # 仅创建1个页面

# 正确的图片路径
img_paths = [
    r"D:\PyModel\PythonProject\pdfProject\images\yjh1.jpg",
    r"D:\PyModel\PythonProject\pdfProject\images\yjh2.jpg",
    r"D:\PyModel\PythonProject\pdfProject\images\yjh3.jpg"
]

# 校验图片是否存在
for img_path in img_paths:
    if not os.path.exists(img_path):
        print(f"❌ 程序终止：图片不存在 → {img_path}")
        sys.exit(1)

# ========== 核心：手动保持宽高比，限制单张图最大高度为80mm ==========
max_height = 80  # 单张图最大高度（适配单页）
for img_path in img_paths:
    # 获取图片原始宽高
    with Image.open(img_path) as img:
        orig_w, orig_h = img.size
    # 计算宽高比
    aspect_ratio = orig_w / orig_h
    # 根据最大高度计算宽度（保持比例）
    new_h = max_height
    new_w = new_h * aspect_ratio
    # 确保宽度不超过页面可用宽度
    page_max_w = pdf.w
    if new_w > page_max_w:
        new_w = page_max_w
        new_h = new_w / aspect_ratio
    # 添加图片
    pdf.image(img_path, w=new_w, h=new_h)
    pdf.ln(8)  # 图片间距

# 保存PDF
pdf.output("三张图片合成一页_无分页.pdf")
print("✅ 成功！3张图片已完全合成【单个PDF页面】→ 三张图片合成一页_无分页.pdf")