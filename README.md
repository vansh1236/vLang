# vLang 🚀

vLang is a simple interpreted programming language built from scratch in Python. It includes a custom lexer, parser, and interpreter capable of executing basic programs with variables, arithmetic operations, and conditional statements.

## Features

- Variable declaration using `let`
- Integer number support
- Arithmetic operations
  - `+`
  - `-`
  - `*`
  - `/`
- Variable assignment
- Conditional statements
  - `if`
  - `else`
- Custom Lexer
- Custom Parser
- AST-based Interpretation

## Project Structure

```text
vLang/
│
├── lexer.py         # Tokenization
├── parser.py        # Syntax analysis
├── interpreter.py   # AST execution
├── main.py          # Entry point
├── sample.vl        # Example program
└── README.md
```

## Example Program

```vlang
let x = 10

if (x > 5) {
    print("Greater")
} else {
    print("Smaller")
}
```

Output:

```text
Greater
```

## How It Works

1. Lexer converts source code into tokens.
2. Parser builds an Abstract Syntax Tree (AST).
3. Interpreter executes the AST.
4. Results are displayed to the user.

## Current Limitations

- Only single `if-else` statements are supported
- No loops (`while`, `for`) yet
- No functions yet
- No classes or objects
- Limited data types

## Future Improvements

- Loops
- Functions
- Strings
- Boolean expressions
- User-defined functions
- Better error handling

## Built With

- Python 3

## Author

**Vansh Tanwar**

Building programming languages to understand compiler and interpreter design from the ground up.
