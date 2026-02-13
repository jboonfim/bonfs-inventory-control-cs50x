<<<<<<< HEAD
from flask import redirect, session
from functools import wraps


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function


def usd(value):
    try:
        value = float(value)
    except (ValueError, TypeError):
        return "$0.00"
=======
from flask import redirect, session
from functools import wraps


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function


def usd(value):
    try:
        value = float(value)
    except (ValueError, TypeError):
        return "$0.00"
>>>>>>> 52e7dffd1a0e2b8973b9830bd27016626c052773
    return f"${value:,.2f}"