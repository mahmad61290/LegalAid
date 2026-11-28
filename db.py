import json
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="legalaid_db"
    )


def save_case(user_name, category, facts, triggered_rules):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO cases (user_name, category, facts_json, triggered_rules)
        VALUES (%s, %s, %s, %s)
    """
    values = (
        user_name,
        category,
        json.dumps(facts),
        json.dumps(triggered_rules)
    )

    cursor.execute(query, values)
    conn.commit()
    case_id = cursor.lastrowid

    cursor.close()
    conn.close()
    return case_id


def get_case(case_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM cases WHERE case_id = %s"
    cursor.execute(query, (case_id,))
    row = cursor.fetchone()

    cursor.close()
    conn.close()
    return row