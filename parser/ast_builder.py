from lark import Transformer
from univision_ast.nodes import (
    ProgramNode,
    AssignmentNode,
    FunctionCallNode,
    VariableNode,
    NumberNode,
    StringNode
)

class ASTBuilder(Transformer):
    
    def start(self, items):
        return ProgramNode(items)
    
    def statement(self, items):
        return items[0]
    
    def IDENTIFIER(self,token):
        return str(token)
    
    def INTEGER(self, token):
        return NumberNode(int(token))
    
    def STRING(self, token):
        value = str(token)[1:-1]
        return StringNode(value)
    
    def expression(self, items):
        item = items[0]

        if isinstance(item, str):
            return VariableNode(item)
        
        return item
    
    def arguments(self, items):
        return items
    
    def function_call(self, items):

        function_name = items[0]

        if len(items) > 1:
            arguments = items[1]
        else:
            arguments = []

        return FunctionCallNode(
            function_name,
            arguments
        )

    def assignment(self, items):

        variable_name = items[0]

        value = items[1]

        return AssignmentNode(
            VariableNode(variable_name),
            value
        )
    
    