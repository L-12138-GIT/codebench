# CodeBench CLI — 命令行入口
# 用法: python -m codebench.cli [run|report] [options]

import argparse
import sys
from codebench.engine import EvaluationEngine
from codebench.reporter import Reporter


def main():
    parser = argparse.ArgumentParser(
        prog="codebench",
        description="CodeBench — 轻量级 AI 代码能力评测框架",
    )
    subparsers = parser.add_subparsers(dest="command", help="子命令")

    # run 子命令
    run_parser = subparsers.add_parser("run", help="运行评测")
    run_parser.add_argument(
        "--lang", type=str, default=None,
        help="按语言筛选（python/javascript/sql）"
    )
    run_parser.add_argument(
        "--task", type=str, default=None,
        help="运行指定任务 ID"
    )
    run_parser.add_argument(
        "--json", action="store_true",
        help="输出 JSON 格式结果"
    )
    run_parser.add_argument(
        "--timeout", type=int, default=10,
        help="单个任务超时秒数（默认 10）"
    )

    # report 子命令
    report_parser = subparsers.add_parser("report", help="查看已注册的任务列表")

    args = parser.parse_args()

    if args.command == "run":
        engine = EvaluationEngine(timeout=args.timeout)

        if args.task:
            result = engine.run_single(args.task)
            if result is None:
                print(f"❌ Task not found: {args.task}")
                sys.exit(1)
            results = [result]
        else:
            results = engine.run_all(language=args.lang)

        reporter = Reporter()
        if args.json:
            print(reporter.to_json(results))
        else:
            reporter.print_console(results)

    elif args.command == "report":
        from codebench.tasks import load_all_tasks
        from codebench.tasks.registry import registry
        load_all_tasks()

        tasks = registry.list_all()
        if not tasks:
            print("No tasks registered.")
            return

        print(f"\n  Registered Tasks ({len(tasks)}):\n")
        for t in tasks:
            print(f"  [{t.id}]")
            print(f"    Name: {t.name}")
            print(f"    Language: {t.language}  |  Difficulty: {t.difficulty}")
            print(f"    Tags: {', '.join(t.tags)}")
            print(f"    Description: {t.description[:80]}...")
            print()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
