# 核心评测引擎
# 负责：加载任务 → 注入参考代码 → 沙箱执行 → 验证结果 → 返回评测记录

import time
from typing import List, Optional
from dataclasses import dataclass, field
from codebench.tasks.registry import Task, registry
from codebench.tasks import load_all_tasks
from codebench.sandbox import Sandbox


@dataclass
class EvalResult:
    """单次评测结果"""
    task_id: str
    task_name: str
    passed: bool
    elapsed_ms: float
    output: str = ""
    expected: str = ""
    error: str = ""
    timed_out: bool = False


class EvaluationEngine:
    """核心评测引擎"""

    def __init__(self, timeout: int = 10):
        self.sandbox = Sandbox(timeout=timeout)
        load_all_tasks()  # 自动发现并加载所有任务

    def evaluate_task(self, task: Task) -> EvalResult:
        """评测单个任务"""
        start = time.time()

        # 构建执行代码：参考答案 + 测试代码
        full_code = f"{task.reference_solution}\n\n{task.test_code}"

        # 在沙箱中执行
        if task.language == "python":
            result = self.sandbox.run_python(full_code)
        elif task.language == "javascript":
            result = self.sandbox.run_javascript(full_code)
        elif task.language == "sql":
            result = self.sandbox.run_sql(task.reference_solution)
        else:
            return EvalResult(
                task_id=task.id,
                task_name=task.name,
                passed=False,
                elapsed_ms=0,
                error=f"Unsupported language: {task.language}",
            )

        elapsed = (time.time() - start) * 1000

        # 判断通过与否
        passed = (
            result["exit_code"] == 0
            and not result["timed_out"]
            and task.expected_output in result["stdout"]
        )

        return EvalResult(
            task_id=task.id,
            task_name=task.name,
            passed=passed,
            elapsed_ms=elapsed,
            output=result["stdout"],
            expected=task.expected_output,
            error=result["stderr"],
            timed_out=result["timed_out"],
        )

    def run_all(self, language: Optional[str] = None) -> List[EvalResult]:
        """运行全部评测"""
        if language:
            tasks = registry.list_by_language(language)
        else:
            tasks = registry.list_all()

        results = []
        for task in tasks:
            result = self.evaluate_task(task)
            results.append(result)
        return results

    def run_single(self, task_id: str) -> Optional[EvalResult]:
        """运行单个任务"""
        task = registry.get(task_id)
        if task is None:
            return None
        return self.evaluate_task(task)
