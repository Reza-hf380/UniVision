from parser.parser import UniVisionParser
from semantic.semantic import (SemanticAnalyzer)
from runtime.runtime import(Interpreter)
import sys

def run_source(source_code, flags=None):

    if flags is None:
        flags = {}
    parser = UniVisionParser()
    ast = parser.build_ast(source_code)

    if flags.get("ast"):
        print("\n=== AST ===")
        print(ast)


    analyzer = SemanticAnalyzer()
    symbol_table = analyzer.analyze(ast)

    if flags.get("semantic"):
        print("\n=== SYMBOL TABLE ===")
        print(symbol_table)

    interpreter = Interpreter()

    if flags.get("debug"):
        print("\n=== EXECUTION START ===")

    
    interpreter.execute(ast)

    if flags.get("debug"):
        print("\n=== EXECUTION END ===")


def run_repl():

    print("UniVision REPL v1.0")
    print("Type 'exit' to quit")

    parser = UniVisionParser()
    analyzer = SemanticAnalyzer()
    interpreter = Interpreter()

    while True:

        try:
            source = input(">>>")

            if source.strip() == "exit":
                break

            ast = parser.build_ast(source)
            analyzer.analyze(ast)
            interpreter.execute(ast)

        except Exception as e:
            print(f"Error: {e}")



def run_file(file_path, flags=None):

    with open(file_path, "r", encoding="utf-8") as file:
        source_code = file.read()

    run_source(source_code, flags)




if __name__ == "__main__":
    
    args = sys.argv[1:]

    if len(args) == 0:
        run_repl()
    
    elif len(args) >= 1:
        file_path = args[0]
        

        flags = {
            "ast": "--ast" in args,
            "semantic": "--semantic" in args,
            "debug": "--debug" in args,
        }

        print("START")
        run_file(file_path, flags)
        print("END")