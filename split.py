import os
from pdf2image import convert_from_path
from PIL import Image

# PDF 路径
pdf_path = "MiniItems.pdf"  # 测试只用了pdf前4页,基本涵盖了全部类型
# 输出目录
output_dir = "output_images"  # 存放切割之后的png图片
os.makedirs(output_dir, exist_ok=True)

# PDF 转 PNG，每页生成一张大图
pages = convert_from_path(pdf_path, dpi=300)  # dpi 可调，300 清晰度

for page_num, page_image in enumerate(pages, start=1):
    width, height = page_image.size
    # 每页切3x3共9张图片,效果比较好
    rows, cols = 2, 3
    tile_width = width // cols
    tile_height = height // rows

    for r in range(rows):
        for c in range(cols):
            left = c * tile_width
            upper = r * tile_height
            right = (c + 1) * tile_width
            lower = (r + 1) * tile_height

            tile = page_image.crop((left, upper, right, lower))
            tile_filename = f"{output_dir}/page{page_num}_r{r + 1}_c{c + 1}.png"
            tile.save(tile_filename)

print("PDF 已切割完成！")