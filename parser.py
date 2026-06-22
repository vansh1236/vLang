class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

    def eat(self, expected_type):
        token = self.current_token()

        if token and token[0] == expected_type:
            self.position += 1
            return token

        raise Exception(f"Expected {expected_type}, got {token}")

    def parse(self):
        statements = []

        while self.current_token():
            statements.append(self.parse_statement())

        return statements

    def parse_statement(self):
        token = self.current_token()

        if token[0] == "LET":
            return self.parse_assignment()

        elif token[0] == "PRINT":
            return self.parse_print()

        elif token[0] == "IF":
            return self.parse_if()

        raise Exception(f"Unknown statement: {token}")

    def parse_assignment(self):
        self.eat("LET")

        name = self.eat("IDENTIFIER")[1]

        self.eat("EQUAL")

        expression = []

        while (
            self.current_token()
            and self.current_token()[0]
            not in ["LET", "PRINT", "IF", "ELSE"]
        ):
            expression.append(self.current_token()[1])
            self.position += 1

        return ("ASSIGN", name, " ".join(expression))

    def parse_print(self):
        self.eat("PRINT")
        self.eat("LPAREN")

        name = self.eat("IDENTIFIER")[1]

        self.eat("RPAREN")

        return ("PRINT", name)

    def parse_if(self):
        self.eat("IF")

        condition = []

        while (
            self.current_token()
            and self.current_token()[0]
            not in ["PRINT", "LET", "ELSE"]
        ):
            condition.append(self.current_token()[1])
            self.position += 1

        if_body = [self.parse_statement()]

        else_body = []

        if self.current_token() and self.current_token()[0] == "ELSE":
            self.eat("ELSE")
            else_body = [self.parse_statement()]

        return (
            "IF",
            " ".join(condition),
            if_body,
            else_body,
        )