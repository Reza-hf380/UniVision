class ProgramNode:

    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f"ProgramNode (statements={self.statements})"
    
class AssignmentNode:

    def __init__(self, variable, value):
        self.variable = variable
        self.value = value

    def __repr__(self):
        return (
            f"Assignment ("
            f"variable={self.variable},"
            f"value={self.value})"
        )
        

class FunctionCallNode:
     
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments

    def __repr__(self):
        return (
            f"FunctionCallNode("
            f"name='{self.name}', "
            f"arguments={self.arguments})"
        )
    

class VariableNode:
    
    def __init__(self, name):
        self.name = name
    
    def __repr__(self):
        return (
            f"VariableNode("
            f"name='{self.name}')"
        )
    

class NumberNode:

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return (
            f"NumberNode("
            f"value={self.value})"
        )
    

class StringNode:
    
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return (
            f"StringNode("
            f"value='{self.value}')"
        )
    
