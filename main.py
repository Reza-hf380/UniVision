from parser.parser import UniVisionParser
from semantic.semantic import (SemanticAnalyzer)
from runtime.runtime import(Interpreter)
import sys

def run_source(source_code):
    parser = UniVisionParser()
    ast = parser.build_ast(source_code)
    analyzer = SemanticAnalyzer()
    analyzer.analyze(ast)
    interpreter = Interpreter()
    interpreter.execute(ast)

def run_file(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        source_code = file.read()

    run_source(source_code)




if __name__ == "__main__":
    file_path = sys.argv[1]
    run_file(file_path)