SENSITIVE_FIELDS = [
    "email",
    "phone",
    "token",
    "ip",
    "invoice",
    "approval",
    "credit"
]

def check_security(query):

    query = query.lower()

    for field in SENSITIVE_FIELDS:
        if field in query:
            return False

    return True