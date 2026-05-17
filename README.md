# 学生信息管理系统

## 项目简介

学生信息管理系统是一个基于 Python 和 MySQL 实现的命令行管理工具，支持学生信息的新增、查询、修改、删除和条件筛选等功能。

项目通过 MySQL 完成数据持久化存储，使用 Python 封装数据库连接、SQL 执行和异常处理逻辑，适合作为 Python 后端开发和数据库基础能力展示项目。

## 技术栈

- Python
- MySQL
- pymysql
- SQL
- CRUD
- 异常处理

## 功能特性

- 添加学生信息
- 查看全部学生信息
- 按学号、姓名或专业关键词查询学生
- 根据学号修改学生信息
- 根据学号删除学生信息
- 对空值、年龄格式、重复学号等情况进行基础校验
- 使用环境变量配置数据库连接信息

## 项目结构

```text
student-management-system
├── main.py
├── schema.sql
├── requirements.txt
├── README.md
└── .gitignore
```

## 数据表设计

`students` 表字段如下：

| 字段 | 说明 |
|---|---|
| id | 自增主键 |
| student_no | 学号，唯一 |
| name | 姓名 |
| age | 年龄 |
| major | 专业 |
| phone | 联系方式 |
| created_at | 创建时间 |

## 安装依赖

```bash
pip install -r requirements.txt
```

## 初始化数据库

登录 MySQL 后执行：

```sql
source e:/项目经历/student-management-system/schema.sql;
```

也可以在 MySQL Workbench 或 Navicat 中打开 `schema.sql` 并执行。

## 配置数据库连接

程序默认连接：

```text
host: localhost
port: 3306
user: root
database: student_management
```

可以通过环境变量修改配置。

Windows PowerShell 示例：

```powershell
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="root"
$env:MYSQL_DATABASE="student_management"
```

如果没有设置 `MYSQL_PASSWORD`，程序启动时会要求输入 MySQL 密码。

## 运行项目

```bash
python main.py
```

## 功能菜单

```text
1. 添加学生
2. 查看全部学生
3. 查询学生
4. 修改学生
5. 删除学生
0. 退出系统
```

## 项目亮点

- 设计学生信息表结构，并使用 MySQL 完成持久化存储
- 使用 Python 封装数据库连接、SQL 执行和异常处理逻辑
- 实现基础 CRUD 功能，覆盖后端开发常见的数据操作场景
- 对输入数据进行校验，避免空值、重复学号和年龄格式错误
- 通过参数化 SQL 执行数据库操作，降低 SQL 注入风险
