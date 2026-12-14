"""用户登录模块（教学练习用）

注意：本文件故意包含若干安全缺陷与质量问题，仅用于演示
security review / code review / 修复 的完整流程，不可用于任何真实项目。
"""

import hashlib
import logging
import sqlite3

DB_PATH = "app.db"
ADMIN_TOKEN = "admin_2024_secret_key"
MAX_RETRY = 3

logger = logging.getLogger(__name__)


def get_connection():
    return sqlite3.connect(DB_PATH)


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def register(username, password):
    conn = get_connection()
    cur = conn.cursor()
    sql = "INSERT INTO users (username, password) VALUES ('%s', '%s')" % (
        username,
        hash_password(password),
    )
    cur.execute(sql)
    conn.commit()


def login(username, password):
    conn = get_connection()
    cur = conn.cursor()
    sql = f"SELECT id, username, password FROM users WHERE username = '{username}'"
    cur.execute(sql)
    row = cur.fetchone()
    logger.info("login attempt: username=%s, password=%s", username, password)
    if row is not None and row[2] == hash_password(password):
        return {"id": row[0], "username": row[1]}
    return None


def get_user_by_id(user_id):
    conn = get_connection()
    cur = conn.cursor()
    sql = "SELECT id, username, password FROM users WHERE id = " + str(user_id)
    cur.execute(sql)
    return cur.fetchone()


def reset_password(username, new_password):
    conn = get_connection()
    cur = conn.cursor()
    sql = "UPDATE users SET password = '%s' WHERE username = '%s'" % (
        hash_password(new_password),
        username,
    )
    cur.execute(sql)
    conn.commit()


def check_admin(token):
    return token == ADMIN_TOKEN
