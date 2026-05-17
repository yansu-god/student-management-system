import os
from getpass import getpass

import pymysql
from pymysql.cursors import DictCursor


DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD") or getpass("请输入 MySQL 密码："),
    "database": os.getenv("MYSQL_DATABASE", "student_management"),
    "charset": "utf8mb4",
    "cursorclass": DictCursor,
}


def get_connection():
    return pymysql.connect(**DB_CONFIG)


def create_student():
    student_no = input("请输入学号：").strip()
    name = input("请输入姓名：").strip()
    age_text = input("请输入年龄：").strip()
    major = input("请输入专业：").strip()
    phone = input("请输入联系方式：").strip()

    if not student_no or not name or not age_text or not major:
        print("学号、姓名、年龄和专业不能为空。")
        return

    if not age_text.isdigit():
        print("年龄必须是数字。")
        return

    sql = """
    insert into students(student_no, name, age, major, phone)
    values (%s, %s, %s, %s, %s)
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql, (student_no, name, int(age_text), major, phone))
            conn.commit()
        print("学生信息添加成功。")
    except pymysql.err.IntegrityError:
        print("添加失败：学号已存在。")
    except pymysql.MySQLError as error:
        print(f"数据库错误：{error}")


def list_students():
    sql = "select id, student_no, name, age, major, phone, created_at from students order by id"

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                rows = cursor.fetchall()
        print_students(rows)
    except pymysql.MySQLError as error:
        print(f"数据库错误：{error}")


def search_students():
    keyword = input("请输入学号、姓名或专业关键词：").strip()

    if not keyword:
        print("查询关键词不能为空。")
        return

    sql = """
    select id, student_no, name, age, major, phone, created_at
    from students
    where student_no like %s or name like %s or major like %s
    order by id
    """
    pattern = f"%{keyword}%"

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql, (pattern, pattern, pattern))
                rows = cursor.fetchall()
        print_students(rows)
    except pymysql.MySQLError as error:
        print(f"数据库错误：{error}")


def update_student():
    student_no = input("请输入要修改的学生学号：").strip()

    if not student_no:
        print("学号不能为空。")
        return

    name = input("请输入新姓名，直接回车表示不修改：").strip()
    age_text = input("请输入新年龄，直接回车表示不修改：").strip()
    major = input("请输入新专业，直接回车表示不修改：").strip()
    phone = input("请输入新联系方式，直接回车表示不修改：").strip()

    fields = []
    values = []

    if name:
        fields.append("name = %s")
        values.append(name)
    if age_text:
        if not age_text.isdigit():
            print("年龄必须是数字。")
            return
        fields.append("age = %s")
        values.append(int(age_text))
    if major:
        fields.append("major = %s")
        values.append(major)
    if phone:
        fields.append("phone = %s")
        values.append(phone)

    if not fields:
        print("没有输入需要修改的内容。")
        return

    values.append(student_no)
    sql = f"update students set {', '.join(fields)} where student_no = %s"

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                affected = cursor.execute(sql, values)
            conn.commit()
        if affected:
            print("学生信息修改成功。")
        else:
            print("未找到对应学号的学生。")
    except pymysql.MySQLError as error:
        print(f"数据库错误：{error}")


def delete_student():
    student_no = input("请输入要删除的学生学号：").strip()

    if not student_no:
        print("学号不能为空。")
        return

    confirm = input(f"确认删除学号为 {student_no} 的学生吗？输入 yes 确认：").strip().lower()

    if confirm != "yes":
        print("已取消删除。")
        return

    sql = "delete from students where student_no = %s"

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                affected = cursor.execute(sql, (student_no,))
            conn.commit()
        if affected:
            print("学生信息删除成功。")
        else:
            print("未找到对应学号的学生。")
    except pymysql.MySQLError as error:
        print(f"数据库错误：{error}")


def print_students(rows):
    if not rows:
        print("暂无学生数据。")
        return

    print("-" * 95)
    print(f"{'ID':<5}{'学号':<15}{'姓名':<10}{'年龄':<8}{'专业':<20}{'联系方式':<18}{'创建时间'}")
    print("-" * 95)

    for row in rows:
        print(
            f"{row['id']:<5}"
            f"{row['student_no']:<15}"
            f"{row['name']:<10}"
            f"{row['age']:<8}"
            f"{row['major']:<20}"
            f"{row.get('phone') or '':<18}"
            f"{row['created_at']}"
        )

    print("-" * 95)


def show_menu():
    print("\n学生信息管理系统")
    print("1. 添加学生")
    print("2. 查看全部学生")
    print("3. 查询学生")
    print("4. 修改学生")
    print("5. 删除学生")
    print("0. 退出系统")


def main():
    actions = {
        "1": create_student,
        "2": list_students,
        "3": search_students,
        "4": update_student,
        "5": delete_student,
    }

    while True:
        show_menu()
        choice = input("请输入功能编号：").strip()

        if choice == "0":
            print("已退出系统。")
            break

        action = actions.get(choice)

        if action is None:
            print("输入错误，请重新选择。")
            continue

        action()


if __name__ == "__main__":
    main()
