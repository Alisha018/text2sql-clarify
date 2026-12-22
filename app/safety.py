
import sqlglot
from sqlglot import exp


def check_sql(sql):
    try:
        parsed = sqlglot.parse(sql, read="sqlite")

        # There must be exactly one SQL statement
        if len(parsed) != 1 or parsed[0] is None:
            return False

        tree = parsed[0]

        # Only SELECT queries are allowed
        if not isinstance(tree, exp.Select):
            return False

        return True

    except Exception:
        return False


if __name__ == "__main__":
    print("SELECT * FROM Customer:", check_sql(
        "SELECT * FROM Customer"
    ))

    print("DELETE FROM Customer:", check_sql(
        "DELETE FROM Customer"
    ))
