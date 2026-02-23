from app.exceptions import InvalidInputError

def validate_number(val: str) -> float:
    # EAFP Paradigm: Try to convert, catch the exception if it fails
    try:
        return float(val)
    except ValueError:
        raise InvalidInputError(f"Cannot convert '{val}' to a number.")
