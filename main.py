from lexer import tokenize
from parser import Parser
from interpreter import Interpreter

with open("sample.vl", "r") as file:
    code = file.read()

tokens = tokenize(code)
parser = Parser(tokens)

ast = parser.parse()

interpreter = Interpreter()
interpreter.execute(ast)