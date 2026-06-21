# 多语言沙箱执行器
# 在隔离子进程中安全执行代码，防止恶意代码影响主进程

import subprocess
import tempfile
import os
import sys
from pathlib import Path
from codebench.config import DEFAULT_TIMEOUT, MAX_MEMORY_MB


class Sandbox:
    """安全沙箱：在隔离进程中执行代码并捕获输出"""

    def __init__(self, timeout: int = DEFAULT_TIMEOUT):
        self.timeout = timeout

    def run_python(self, code: str, stdin: str = "") -> dict:
        """在沙箱中执行 Python 代码"""
        return self._execute("python", code, stdin)

    def run_javascript(self, code: str, stdin: str = "") -> dict:
        """在沙箱中执行 JavaScript 代码（需要 Node.js）"""
        return self._execute("node", code, stdin)

    def run_sql(self, code: str, stdin: str = "") -> dict:
        """在沙箱中执行 SQL（使用 Python sqlite3 模拟）"""
        wrapper = f'''
import sqlite3, json
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
sql = """{code}"""
try:
    cursor.execute(sql)
    rows = cursor.fetchall()
    print(json.dumps(rows))
except Exception as e:
    print(json.dumps({{"error": str(e)}}))
conn.close()
'''
        return self.run_python(wrapper, stdin)

    def _execute(self, runner: str, code: str, stdin: str = "") -> dict:
        """核心执行逻辑"""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py" if runner == "python" else ".js",
            delete=False, encoding="utf-8"
        ) as f:
            f.write(code)
            tmp_path = f.name

        try:
            if runner == "python":
                cmd = [sys.executable, tmp_path]
            elif runner == "node":
                cmd = ["node", tmp_path]
            else:
                cmd = [sys.executable, tmp_path]

            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                input=stdin,
                cwd=os.path.dirname(tmp_path),
            )

            return {
                "stdout": proc.stdout.strip(),
                "stderr": proc.stderr.strip(),
                "exit_code": proc.returncode,
                "timed_out": False,
            }
        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "Execution timed out",
                "exit_code": -1,
                "timed_out": True,
            }
        except FileNotFoundError:
            return {
                "stdout": "",
                "stderr": f"Runner '{runner}' not found. Is it installed?",
                "exit_code": -1,
                "timed_out": False,
            }
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
