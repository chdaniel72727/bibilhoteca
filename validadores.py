import re

EMAIL_PATTERN = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
MATRICULA_PATTERN = re.compile(r"^[A-Z]{2}\d{6}$")


def validar_email(email: str) -> bool:
    if not isinstance(email, str):
        return False
    return bool(EMAIL_PATTERN.match(email.strip()))


def validar_matricula(matricula: str) -> bool:
    if not isinstance(matricula, str):
        return False
    return bool(MATRICULA_PATTERN.match(matricula.strip()))
