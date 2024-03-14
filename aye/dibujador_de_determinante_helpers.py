def to_string_with_parentheses_if_negative(value):
    if value < 0:
        return "(" + str(value) + ")"
    else:
        return str(value)


