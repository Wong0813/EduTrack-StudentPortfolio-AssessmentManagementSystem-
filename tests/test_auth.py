"""Unit tests for EduTrack authentication service."""
from src.services.auth_service import hash_password, verify_password


def test_basic_login():
    salt = "edutrack_salt"
    pw = "Student123"
    stored = hash_password(pw, salt)
    assert verify_password(pw, stored, salt) is True


def test_special_char_password_login():
    salt = "edutrack_salt"
    pw = "Pass+Word!2026"
    stored = hash_password(pw, salt)
    assert verify_password(pw, stored, salt) is True
    assert verify_password("Wrong+Pass", stored, salt) is False
