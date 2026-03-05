import requests
import os
from PIL import Image

# 允许处理大图，避免像素超标
Image.MAX_IMAGE_PIXELS = None


def ocr_space_file(file_path, api_key, language='chs', ocr_engine=2):
    """
    使用 OCR.space API（OCR Engine 2）识别单张图片文件（默认中文）
    """
    payload = {
        'isOverlayRequired': False,
        'apikey': api_key,
        'language': language,
        'OCREngine': ocr_engine
    }

    with open(file_path, 'rb') as f:
        r = requests.post(
            'https://api.ocr.space/parse/image',
            files={os.path.basename(file_path): f},
            data=payload,
        )

    result = r.json()
    print(f"OCR.space 返回状态: {result.get('OCRExitCode')}，错误信息: {result.get('ErrorMessage')}")  # 调试用

    parsed_text = ""
    if result.get("ParsedResults"):
        for page in result["ParsedResults"]:
            parsed_text += page.get("ParsedText", "") + "\n"

    return parsed_text.strip()


def ocr_images_in_folder(folder_path, api_key, language='chs', ocr_engine=2):
    """
    批量识别文件夹内所有 PNG 图片的文字
    """
    all_text = ""
    # 获取 folder_path 下所有 PNG 文件，按文件名排序
    image_files = sorted([f for f in os.listdir(folder_path) if f.lower().endswith('.png')])

    for i, img_file in enumerate(image_files, start=1):
        img_path = os.path.join(folder_path, img_file)
        print(f"正在识别第 {i} 张图片: {img_file}")
        text = ocr_space_file(img_path, api_key, language, ocr_engine)
        all_text += text + "\n"

    return all_text.strip()


# 正式处理
API_KEY = ""  # 输入API
image_folder = "output_images"  # PNG 图片文件夹路径

# 中文识别
text = ocr_images_in_folder(image_folder, api_key=API_KEY)

# 保存到文本文件
with open("extracted_text.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("文字已保存到 extracted_text.txt")