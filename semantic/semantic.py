from semantic.symbol_table import SymbolTable

from univision_ast.nodes import (
    ProgramNode,
    AssignmentNode,
    FunctionCallNode,
    VariableNode
)

class SemanticError(Exception):
    pass

class SemanticAnalyzer:

    def __init__(self):
        self.symbol_table = SymbolTable()

        self.builtin_functions = {
            "load": 1,
            "show": 1,
            "save": 2,
            "grayscale": 1,
            "resize": 3,
            "rotate": 2,
            "crop": 5,
            "blur": 1,
            "brightness":2,
            "contrast": 2,
            "sharpen": 2,
            "edge_detect": 1,
            "threshold": 2
            
        }

    def analyze(self, ast):
        if isinstance(ast, ProgramNode):
            for statement in ast.statements:
                self.analyze(statement)
        
        elif isinstance(ast, AssignmentNode):
            variable_name = ast.variable.name
            self.symbol_table.define(variable_name)
            self.analyze(ast.value)

        elif isinstance(ast, FunctionCallNode):

            if ast.name not in self.builtin_functions:
                raise SemanticError(
                    f"Function '{ast.name}' is not defined."
                )
            
            expected_args = self.builtin_functions[ast.name]
            received_args = len(ast.arguments)
            if received_args != expected_args:
                raise SemanticError(
                    f"Function '{ast.name}' expects "
                    f"{expected_args} argument(s), "
                    f"but got {received_args}."
                )

            for argument in ast.arguments:
                self.analyze(argument)

        elif isinstance(ast, VariableNode):
            print("CHECKING VARIABLE:", ast.name)
            if not self.symbol_table.exists(ast.name):
                raise SemanticError(
                    f"Variable '{ast.name}' is not defined."
                )


        return self.symbol_table
    