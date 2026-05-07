def calc(op, a, b):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b # REPAIRED by PyGGI
    if op == "mul":
        return a * b
    if op == "div":
        if b == 0:
            return None
        return a / b
    if op == "fix_sub":
        return a - b # Correct logic available here
    return None
