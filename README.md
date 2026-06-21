# CodeBench — 轻量级 AI 代码能力评测框架

> 从零搭建的 Benchmark 系统。造轮子，不调包。

## 动机

AI 模型越来越会写代码，但怎么判断它写得好不好？现有的评测要么太重，要么太虚。

CodeBench 是我从零实现的一套评测基础设施——注册任务 → 沙箱执行 → 自动判分，一条命令出结果。

## 做了什么

- **评测引擎**：参考代码 + 测试用例 → 沙箱子进程执行 → stdout 比对 → PASS/FAIL
- **沙箱隔离**：subprocess + 	empfile，多语言支持（Python/JS/SQL），可扩展
- **任务注册中心**：丢文件自动发现，加题不用改框架代码
- **评分报告**：控制台实时输出 + JSON 结构化导出
- **真实场景测试集**：6 道题覆盖字符串处理、哈希表、规则引擎、JSON 解析、SQL 构造、栈算法

## 跑一下

`ash
git clone https://github.com/你的用户名/codebench.git
cd codebench
python -m codebench.cli run
`

`
============================================================
  CodeBench -- AI Code Capability Benchmark
============================================================

  [task_001_string_reverse] 字符串反转                 PASS  (28ms)
  [task_002_two_sum] 两数之和                           PASS  (27ms)
  [task_003_fizzbuzz] FizzBuzz（可配置版）              PASS  (25ms)
  [task_004_json_parser] JSON 字段提取器                PASS  (42ms)
  [task_005_sql_builder] SQL 查询构造器                 PASS  (32ms)
  [task_006_bracket_match] 括号匹配检查                 PASS  (33ms)

------------------------------------------------------------
  Total: 6/6 passed  |  Score: 100.0%  |  Time: 0.21s
============================================================
`

## 技术栈

Python 3.10+ · subprocess沙箱 · tempfile隔离 · JSON报告

## License

MIT
