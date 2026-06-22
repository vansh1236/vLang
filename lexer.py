import re

TOKEN_SPECIFICATION = [
    # Keywords
    ("LET", r"let\b"),
    ("PRINT", r"print\b"),
    ("IF", r"if\b"),
    ("ELSE", r"else\b"),

    # Comparison Operators
    ("EQ", r"=="),
    ("NE", r"!="),
    ("GTE", r">="),
    ("LTE", r"<="),
    ("GT", r">"),
    ("LT", r"<"),

    # Arithmetic Operators
    ("PLUS", r"\+"),
    ("MINUS", r"-"),
    ("MULTIPLY", r"\*"),
    ("DIVIDE", r"/"),

    # Assignment
    ("EQUAL", r"="),

    # Parentheses
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),

    # Values
    ("NUMBER", r"\d+"),
    ("IDENTIFIER", r"[a-zA-Z_][a-zA-Z0-9_]*"),

    # Ignore spaces, tabs, newlines
    ("SKIP", r"[ \t\n]+"),

    # Catch invalid characters
    ("MISMATCH", r"."),
]


def tokenize(code):
    tokens = []

    regex = "|".join(
        f"(?P<{name}>{pattern})"
        for name, pattern in TOKEN_SPECIFICATION
    )

    for match in re.finditer(regex, code):
        token_type = match.lastgroup
        value = match.group()

        if token_type == "SKIP":
            continue

        if token_type == "MISMATCH":
            raise SyntaxError(f"Unexpected character: {value}")

        tokens.append((token_type, value))

    return tokens


# Testing
if __name__ == "__main__":
    code = """
let x = 10
let y = 20
let z = x + y

if z >= 30
print(z)
else
print(x)
"""

    print(tokenize(code))