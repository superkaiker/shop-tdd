
from password import is_valid_password


def test_password_must_have_at_least_8_characters():
    assert is_valid_password("abc12345") is True


def test_password_must_contain_at_least_one_number():
    assert is_valid_password("abcdefgh") is False


def test_password_must_not_contain_spaces():
    assert is_valid_password("abc 12345") is False

def test_password_with_7_characters_is_invalid():
    assert is_valid_password("abc1234") is False