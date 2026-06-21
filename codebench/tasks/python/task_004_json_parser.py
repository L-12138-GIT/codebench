# Task 004: JSON 字段提取器（真实场景模拟）
# 难度: medium | 考察: 数据解析、错误处理

from codebench.tasks.registry import Task, registry

task_004 = Task(
    id="task_004_json_parser",
    name="JSON 字段提取器",
    description='''
实现函数 extract_fields(json_str, fields)。
- json_str: JSON 格式字符串
- fields: 要提取的字段列表，支持点号分隔的嵌套路径，如 ["name", "address.city", "age"]
- 返回字典，key 为字段路径，value 为对应的值
- 如果字段不存在，value 为 None
- 如果 json_str 格式非法，返回 {"error": "Invalid JSON"}
'''.strip(),
    language="python",
    difficulty="medium",
    tags=["data", "json", "error-handling", "real-world"],
    reference_solution="""
import json

def extract_fields(json_str, fields):
    try:
        data = json.loads(json_str)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON"}

    result = {}
    for field in fields:
        keys = field.split(".")
        value = data
        try:
            for key in keys:
                value = value[key]
            result[field] = value
        except (KeyError, TypeError):
            result[field] = None
    return result
""".strip(),
    test_code="""
# 正常嵌套提取
json1 = '{"name": "Alice", "age": 25, "address": {"city": "Shanghai", "zip": "200000"}}'
assert extract_fields(json1, ["name", "address.city", "age"]) == {
    "name": "Alice", "address.city": "Shanghai", "age": 25
}

# 字段不存在
assert extract_fields(json1, ["name", "address.country"]) == {
    "name": "Alice", "address.country": None
}

# 非法 JSON
assert extract_fields("{bad json", ["name"]) == {"error": "Invalid JSON"}

# 空字段列表
assert extract_fields(json1, []) == {}

print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_004)
