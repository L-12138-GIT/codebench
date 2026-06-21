# 任务注册中心
# 管理所有 Benchmark 任务，支持按语言/标签筛选

from typing import Callable, Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class Task:
    """单个 Benchmark 任务"""
    id: str                        # 任务唯一标识
    name: str                      # 任务名称
    description: str               # 任务描述（给被测对象看的）
    language: str                  # 编程语言
    difficulty: str                # 难度：easy / medium / hard
    tags: List[str] = field(default_factory=list)
    reference_solution: str = ""   # 参考答案
    test_code: str = ""            # 测试/验证代码
    expected_output: str = ""      # 预期输出
    timeout: int = 10              # 单独超时


class TaskRegistry:
    """任务注册中心"""

    def __init__(self):
        self._tasks: Dict[str, Task] = {}

    def register(self, task: Task):
        """注册一个任务"""
        self._tasks[task.id] = task

    def get(self, task_id: str) -> Optional[Task]:
        """按 ID 获取任务"""
        return self._tasks.get(task_id)

    def list_by_language(self, language: str) -> List[Task]:
        """按语言筛选"""
        return [t for t in self._tasks.values() if t.language == language]

    def list_by_difficulty(self, difficulty: str) -> List[Task]:
        """按难度筛选"""
        return [t for t in self._tasks.values() if t.difficulty == difficulty]

    def list_all(self) -> List[Task]:
        """获取全部任务"""
        return list(self._tasks.values())

    def count(self) -> int:
        """任务总数"""
        return len(self._tasks)


# 全局注册中心实例
registry = TaskRegistry()
