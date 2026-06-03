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
            "load",
            "show",
            "grayscale"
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

            for argument in ast.arguments:
                self.analyze(argument)

        elif isinstance(ast, VariableNode):
            print("CHECKING VARIABLE:", ast.name)
            if not self.symbol_table.exists(ast.name):
                raise SemanticError(
                    f"Variable '{ast.name}' is not defined."
                )


        return self.symbol_table
    