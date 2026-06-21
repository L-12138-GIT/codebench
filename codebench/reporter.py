import json
from typing import List
from codebench.engine import EvalResult


class Reporter:

    def print_console(self, results: List[EvalResult]):
        if not results:
            print("\n  [WARN] No tasks to evaluate.\n")
            return

        print("\n" + "=" * 60)
        print("  CodeBench -- AI Code Capability Benchmark")
        print("=" * 60 + "\n")

        passed_count = 0
        for r in results:
            status = "PASS" if r.passed else "FAIL"
            print(f"  [{r.task_id}] {r.task_name:<25} {status:>8}  ({r.elapsed_ms:.0f}ms)")
            if not r.passed:
                if r.timed_out:
                    print(f"           +-- Reason: timed out")
                elif r.error:
                    print(f"           +-- Error: {r.error[:80]}")
                else:
                    print(f"           +-- Expected '{r.expected}', got '{r.output[:60]}'")
            if r.passed:
                passed_count += 1

        total = len(results)
        score = (passed_count / total * 100) if total > 0 else 0
        total_time = sum(r.elapsed_ms for r in results) / 1000

        print("\n" + "-" * 60)
        print(f"  Total: {passed_count}/{total} passed  |  Score: {score:.1f}%  |  Time: {total_time:.2f}s")
        print("=" * 60 + "\n")

    def to_json(self, results: List[EvalResult]) -> str:
        data = {
            "summary": {
                "total": len(results),
                "passed": sum(1 for r in results if r.passed),
                "failed": sum(1 for r in results if not r.passed),
                "score": round(
                    sum(1 for r in results if r.passed) / len(results) * 100, 1
                ) if results else 0,
                "total_time_ms": round(sum(r.elapsed_ms for r in results), 2),
            },
            "details": [
                {
                    "task_id": r.task_id,
                    "task_name": r.task_name,
                    "passed": r.passed,
                    "elapsed_ms": round(r.elapsed_ms, 2),
                    "error": r.error,
                }
                for r in results
            ],
        }
        return json.dumps(data, indent=2, ensure_ascii=False)
