def compute_access_level(control, artist):
    return control * 3 + len(artist)

def validate_access(level, control):
    threshold = control * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"

def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

@audit_log
def authorize(control, artist):
    level = compute_access_level(control, artist)
    decision = validate_access(level, control)
    print("Access Level:", level)
    print("Threshold:", control * 5)
    return decision