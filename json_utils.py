import re

def extract_nothink_json(text):
    # 使用正则表达式匹配JSON部分
    json_pattern = r'\{.*\}'
    match = re.search(json_pattern, text, re.DOTALL)
    if match:
        return match.group()
    return None

# 示例输入
input_text = """<think>

</think>

{"action": "tool_call", "tool_calls": [{"name": "get_current_time", "order": 1}]}"""

# 提取JSON部分
json_part = extract_nothink_json(input_text)
print(json_part)