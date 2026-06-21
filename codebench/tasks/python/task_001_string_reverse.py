# Task 001: 字符串反转（处理边界情况）
# 难度: easy | 考察: 字符串操作、边界处理

from codebench.tasks.registry import Task, registry

task_001 = Task(
    id="task_001_string_reverse",
    name="字符串反转",
    description="实现一个函数 reverse_string(s)，接收一个字符串，返回反转后的字符串。要求：空字符串返回空字符串，保留 Unicode 字符正确性。",
    language="python",
    difficulty="easy",
    tags=["string", "basic"],
    reference_solution="""
def reverse_string(s):
    return s[::-1]
""".strip(),
    test_code="""
# 测试用例
assert reverse_string("hello") == "olleh"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("你好世界") == "界世好你"
assert reverse_string("a b c") == "c b a"
print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_001)
