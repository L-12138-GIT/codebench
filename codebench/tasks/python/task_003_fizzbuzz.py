# Task 003: FizzBuzz（但要求支持自定义规则）
# 难度: easy | 考察: 函数设计、参数化

from codebench.tasks.registry import Task, registry

task_003 = Task(
    id="task_003_fizzbuzz",
    name="FizzBuzz（可配置版）",
    description="实现函数 fizzbuzz(n, rules)，其中 rules 是一个字典如 {3: 'Fizz', 5: 'Buzz'}。\n从 1 到 n，对于每个数：如果它同时被多个 key 整除，拼接对应的 value；否则返回数字本身的字符串。返回字符串列表。",
    language="python",
    difficulty="medium",
    tags=["logic", "function-design"],
    reference_solution="""
def fizzbuzz(n, rules):
    result = []
    for i in range(1, n + 1):
        out = ""
        for divisor, word in sorted(rules.items()):
            if i % divisor == 0:
                out += word
        result.append(out or str(i))
    return result
""".strip(),
    test_code="""
# 经典 FizzBuzz
assert fizzbuzz(15, {3: "Fizz", 5: "Buzz"}) == [
    "1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz",
    "11","Fizz","13","14","FizzBuzz"
]

# 空规则
assert fizzbuzz(5, {}) == ["1","2","3","4","5"]

# 自定义规则
assert fizzbuzz(6, {2: "Even", 3: "Tri"}) == [
    "1","Even","Tri","Even","5","EvenTri"
]

print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_003)
