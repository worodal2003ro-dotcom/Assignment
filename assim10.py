import re

before_at = r"[A-Za-z0-9._%+\-]+"
after_at = r"[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}"
all_email = re.compile(rf"{before_at}@{after_at}")


def Verify_email(email):
    if not isinstance(email, str) or not email:
        return False
    return all_email.fullmatch(email) is not None