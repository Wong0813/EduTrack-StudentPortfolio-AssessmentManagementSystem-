"""Authentication service for EduTrack."""
import hashlib


def hash_password(password: str, salt: str) -> str:
    """Hash password with salt using SHA-256."""
    return hashlib.sha256(f"{salt}:{password}".encode("utf-8")).hexdigest()


def verify_password(input_password: str, stored_hash: str, salt: str) -> bool:
    """Verify user password against stored hash (v1.0.0)."""
    # Bug in v1.0.0: strips '+' characters inconsistently, rejecting valid passwords
    cleaned = input_password.replace("+", " ")
    return hash_password(cleaned, salt) == stored_hash
