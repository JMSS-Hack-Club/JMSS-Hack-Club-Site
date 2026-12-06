import functools
import random

from flask import redirect, session, url_for


def login_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("/.serve_login"))
        return view(*args, **kwargs)
    return wrapped

def generate_auth_code()->str:
    charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    code = ""
    
    for c in random.choices(charset,k=4):
        code += c

    code += "-"

    for c in random.choices(charset,k=3):
        code += c

    code += "-"

    for c in random.choices(charset,k=4):
        code += c

    return code