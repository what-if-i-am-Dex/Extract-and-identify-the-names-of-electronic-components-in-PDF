import os
from openai import OpenAI
import pandas as pd

# ---------- 分段函数 ----------
def chunk_text(text, max_chars=3000):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + max_chars])
        start += max_chars
    return chunks

# ---------- 调用 DeepSeek-V3 识别元器件 ----------
def recognize_components(text_chunks):
    os.environ["HF_TOKEN"] = ""  # 输入令牌
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=os.environ["HF_TOKEN"],
    )

    results = []
    for i, chunk in enumerate(text_chunks, 1):
        completion = client.chat.completions.create(
            model="deepseek-ai/DeepSeek-V3.2:novita",
            messages=[
                {
                    "role": "user",
                    "content": f"请识别下面文字里的所有元器件名称，每个换行输出，不要输出其他任何内容，只输出元器件名称（注意，文字内容包括很多乱码和空格，可能需要你自行想象补全,常见的元器件类型如驾驶室熔断器盒、起动开关、右底盘电线束、右组合开关、组合仪表-2等)：\n{chunk}"
                }
            ],
        )
        # DeepSeek-V3 返回结构也是 choices[0].message.content
        content = completion.choices[0].message.content
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        results.extend(lines)
        print(f"Chunk {i} 完成，识别到 {len(lines)} 个元器件")
    return list(set(results))  # 去重

# ---------- 保存结果 ----------
def save_results(components, txt_file="components.txt", xlsx_file="components.xlsx"):
    # 保存 TXT
    with open(txt_file, "w", encoding="utf-8") as f:
        f.write("\n".join(components))
    print(f"已保存去重 TXT：{txt_file}")

    # 保存 XLSX
    df = pd.DataFrame({"Component": components})
    df.to_excel(xlsx_file, index=False)
    print(f"已保存 XLSX：{xlsx_file}")

# ---------- 主流程 ----------
if __name__ == "__main__":
    # 读取提取好的 PDF 文本
    with open("extracted_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("开始分段识别元器件...")
    chunks = chunk_text(text, max_chars=3000)
    components = recognize_components(chunks)

    print(f"识别完成，共 {len(components)} 个去重元器件")
    save_results(components)
