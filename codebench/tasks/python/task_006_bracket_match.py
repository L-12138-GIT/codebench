# Task 006: 括号匹配检查
# 难度: medium | 考察: 栈、字符串处理

from codebench.tasks.registry import Task, registry

task_006 = Task(
    id="task_006_bracket_match",
    name="括号匹配检查",
    description='''
实现函数 is_valid_brackets(s)，判断字符串中的括号是否正确匹配。
支持三种括号：() [] {}
规则：
- 左括号必须用相同类型的右括号闭合
- 左括号必须以正确的顺序闭合
- 空字符串视为有效
- 返回 True 或 False
'''.strip(),
    language="python",
    difficulty="medium",
    tags=["stack", "string", "algorithm"],
    reference_solution="""
def is_valid_brackets(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0
""".strip(),
    test_code="""
assert is_valid_brackets("") == True
assert is_valid_brackets("()") == True
assert is_valid_brackets("()[]{}") == True
assert is_valid_brackets("(]") == False
assert is_valid_brackets("([)]") == False
assert is_valid_brackets("{[]}") == True
assert is_valid_brackets("(((") == False
print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_006)
