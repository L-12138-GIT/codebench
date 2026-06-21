# 自动发现并加载所有任务模块
import importlib
import pkgutil
from pathlib import Path

def load_all_tasks():
    """"自动发现 tasks/ 目录下所有 Python 任务模块并加载"""
    tasks_dir = Path(__file__).parent
    for finder, name, ispkg in pkgutil.iter_modules([str(tasks_dir)]):
        if ispkg:
            # 递归加载子包（如 tasks/python/）
            subpkg = importlib.import_module(f"codebench.tasks.{name}")
            for subfinder, subname, subispkg in pkgutil.iter_modules([str(Path(subpkg.__path__[0]))]):
                importlib.import_module(f"codebench.tasks.{name}.{subname}")
