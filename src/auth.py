import hashlib
import json
import secrets
from pathlib import Path

TEACHERS_FILE = Path(__file__).parent / "teachers.json"
PBKDF2_ITERATIONS = 100_000


def new_salt() -> str:
    return secrets.token_hex(16)


def hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), PBKDF2_ITERATIONS
    ).hex()


def load_teachers(path: Path = TEACHERS_FILE) -> dict:
    with open(path, encoding="utf-8") as file:
        return {teacher["username"]: teacher for teacher in json.load(file)["teachers"]}


def save_teachers(teachers: dict, path: Path = TEACHERS_FILE) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"teachers": list(teachers.values())}, file, indent=2)
        file.write("\n")


def verify_password(teachers: dict, username: str, password: str) -> bool:
    teacher = teachers.get(username)
    if teacher is None:
        return False
    digest = hash_password(password, teacher["salt"])
    return secrets.compare_digest(digest, teacher["password_hash"])
