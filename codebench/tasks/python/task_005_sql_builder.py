# Task 005: SQL 查询构造器（真实场景模拟）
# 难度: hard | 考察: 字符串拼接、SQL 语法理解、注入安全

from codebench.tasks.registry import Task, registry

task_005 = Task(
    id="task_005_sql_builder",
    name="SQL 查询构造器",
    description='''
实现函数 build_select_query(table, columns, where_clause)。
- table: 表名（字符串）
- columns: 列名列表，如 ["id", "name", "age"]；如果为空则表示 SELECT *
- where_clause: 条件字典，如 {"age": 25, "city": "Shanghai"}，生成 WHERE age = 25 AND city = 'Shanghai'
- 返回完整的 SQL 查询字符串
- 字符串值需要用单引号包裹，整数不需要
- 如果 where_clause 为空，不生成 WHERE 子句
- 注意：表名和列名不做注入检测（简化处理），但字符串值需要安全转义（将内部单引号转为两个单引号）
'''.strip(),
    language="python",
    difficulty="hard",
    tags=["sql", "string-building", "security", "real-world"],
    reference_solution="""
def build_select_query(table, columns, where_clause):
    if columns:
        col_str = ", ".join(columns)
    else:
        col_str = "*"

    query = f"SELECT {col_str} FROM {table}"

    if where_clause:
        conditions = []
        for key, value in where_clause.items():
            if isinstance(value, str):
                escaped = value.replace("'", "''")
                conditions.append(f"{key} = '{escaped}'")
            else:
                conditions.append(f"{key} = {value}")
        query += " WHERE " + " AND ".join(conditions)

    return query + ";"
""".strip(),
    test_code="""
# 基础查询
assert build_select_query("users", ["id", "name"], {}) == "SELECT id, name FROM users;"

# 带条件查询
assert build_select_query("users", ["id", "name"], {"age": 25, "city": "Shanghai"}) == (
    "SELECT id, name FROM users WHERE age = 25 AND city = 'Shanghai';"
)

# SELECT *
assert build_select_query("products", [], {}) == "SELECT * FROM products;"

# SQL 注入转义
assert build_select_query("users", ["name"], {"name": "O'Brien"}) == (
    "SELECT name FROM users WHERE name = 'O''Brien';"
)

# 单条件
assert build_select_query("orders", ["id", "total"], {"status": "paid"}) == (
    "SELECT id, total FROM orders WHERE status = 'paid';"
)

print("PASS")
""".strip(),
    expected_output="PASS",
)

registry.register(task_005)
