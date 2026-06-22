class Interpreter:
    def __init__(self):
        self.variables = {}

    def evaluate(self, expr):
        return eval(expr, {}, self.variables)

    def execute(self, ast):
        for node in ast:

            if node[0] == "ASSIGN":
                _, name, value = node

                self.variables[name] = self.evaluate(value)

            elif node[0] == "PRINT":
                _, name = node

                if name in self.variables:
                    print(self.variables[name])
                else:
                    print(name)

            elif node[0] == "IF":
                _, condition, if_body, else_body = node

                if eval(condition, {}, self.variables):
                    self.execute(if_body)
                else:
                    self.execute(else_body)