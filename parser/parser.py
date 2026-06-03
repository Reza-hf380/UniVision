from lark import Lark
from lark.exceptions import LarkError
from parser.ast_builder import ASTBuilder
from semantic.semantic import SemanticAnalyzer

class UniVisionParser:
    def __init__(self, grammer_path="grammer/grammer.lark"):
        with open(grammer_path, "r") as file:
            grammer = file.read()
            self.parser = Lark(grammer)

    def parse_text(self, source_code):

        try:
            return self.parser.parse(source_code)
        except LarkError as error:
            raise SyntaxError(f"UniVision syntax error: {error}")
        
    
    def parse_file(self, file_path):
        
        try:
            with open(file_path, "r") as file:
                source_code = file.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found:{file_path}")

        return self.parse_text(source_code)
    
    def build_ast(self, source_code):

        parse_tree = self.parse_text(source_code)

        builder = ASTBuilder()

        return builder.transform(parse_tree)        

if __name__ == "__main__":

    parser = UniVisionParser()

    with open("examples/example1.uv", "r") as file:
        source_code = file.read()

    ast = parser.build_ast(source_code)

    print(ast)

    analyzer = SemanticAnalyzer()
    symbol_table = analyzer.analyze(ast)

    print(symbol_table)
    
    
