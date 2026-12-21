
import sqlite3
from app.db import DB_PATH


def get_table_names():
    conn = sqlite3.connect(f'file:{DB_PATH}?mode=ro', uri=True)
    rows = conn.execute('''
        SELECT name FROM sqlite_master
        WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
    ''').fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_schema_text(sample_count=3):
    conn = sqlite3.connect(f'file:{DB_PATH}?mode=ro', uri=True)
    blocks = []

    for table in get_table_names():
        lines = [f'TABLE {table}']

        for col in conn.execute(f'PRAGMA table_info({table})').fetchall():
            col_name, col_type = col[1], col[2]

            samples = conn.execute(
                f'SELECT DISTINCT "{col_name}" FROM "{table}" '
                f'WHERE "{col_name}" IS NOT NULL LIMIT {sample_count}'
            ).fetchall()

            sample_text = ', '.join(str(s[0]) for s in samples)
            lines.append(f'  - {col_name} ({col_type}) e.g. {sample_text}')

        for fk in conn.execute(f'PRAGMA foreign_key_list("{table}")').fetchall():
            lines.append(f'  FOREIGN KEY: {fk[3]} -> {fk[2]}.{fk[4]}')

        blocks.append('\n'.join(lines))

    conn.close()
    return '\n\n'.join(blocks)


if __name__ == '__main__':
    print(get_schema_text())
