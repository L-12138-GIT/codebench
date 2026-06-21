# Task 002: 两数之和（返回下标）
# 难度: easy | 考察: 哈希表、算法思维

from codebench.tasks.registry import Task, registry

task_002 = Task(
    id="task_002_two_sum",
    name="两数之和",
    description="实现函数 two_sum(nums, target)，在整数列表 nums 中找出和为 target 的两个数的下标，返回 [i, j]。假设有且仅有一组解，且 i < j。",
    language="python",
    difficulty="easy",
    tags=["array", "hashmap", "algorithm"],
    reference_solution="""
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [seen[diff], i]
        seen[n] = i
""".strip(),
    test_code="""
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([0, 4, 3, 0], 0) == [0, 3]
assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
assert two_sum([1, 1], 2) == [0, 1]
print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_002)
