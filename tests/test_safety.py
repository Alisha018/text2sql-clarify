
from app.safety import check_sql


def test_select_is_allowed():
    assert check_sql("SELECT * FROM Customer") is True


def test_delete_is_blocked():
    assert check_sql("DELETE FROM Customer") is False


def test_update_is_blocked():
    assert check_sql("UPDATE Customer SET FirstName = 'John'") is False


def test_drop_is_blocked():
    assert check_sql("DROP TABLE Customer") is False


def test_multiple_queries_are_blocked():
    assert check_sql("SELECT * FROM Customer; DELETE FROM Customer") is False
