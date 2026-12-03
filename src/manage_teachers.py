"""Add or update a teacher login in teachers.json.

Usage: python manage_teachers.py <username>
"""

import getpass
import sys

from auth import TEACHERS_FILE, hash_password, load_teachers, new_salt, save_teachers


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Uso: python manage_teachers.py <username>")

    username = sys.argv[1]
    password = getpass.getpass("Senha: ")
    if not password:
        sys.exit("A senha não pode ser vazia.")

    salt = new_salt()
    teachers = load_teachers()
    teachers[username] = {
        "username": username,
        "salt": salt,
        "password_hash": hash_password(password, salt),
    }
    save_teachers(teachers)
    print(f"Professor '{username}' salvo em {TEACHERS_FILE}")


if __name__ == "__main__":
    main()
