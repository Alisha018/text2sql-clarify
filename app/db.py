
import sqlite3

DB_PATH = 'data/chinook.db'


def run_query(sql):
    conn = sqlite3.connect(f'file:{DB_PATH}?mode=ro', uri=True)
    try:
        cursor = conn.execute(sql)
        columns = [d[0] for d in cursor.description] if cursor.description else []
        rows = cursor.fetchall()
        return columns, rows
    finally:
        conn.close()


if __name__ == '__main__':
    cols, rows = run_query('SELECT * FROM Artist LIMIT 5')
    print(cols)
    for row in rows:
        print(row)
