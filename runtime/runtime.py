from runtime.image_operations import (
    load_image,
    show_image,
    save_image,
    grayscale_image)

from univision_ast.nodes import (
    ProgramNode,
    AssignmentNode,
    FunctionCallNode,
    VariableNode,
    NumberNode,
    StringNode
)


class RuntimeEnvironment:

    def __init__(self):
        self.variables = {}

    def set_variables(
            self,
            name,
            value
    ):
        self.variables[name] = value

    def get_variable(
            self,
            name
    ):
        return self.variables.get(name)
    
    def __repr__(self):
        return (
            f"RuntimeEnvironment("
            f"{self.variables})"
        )
    
class Interpreter:

    def __init__(self):
        self.environment = ( RuntimeEnvironment() )

    def execute(self, node):
        if isinstance (node, ProgramNode):
            for  statement in (node.statements):
                self.execute(statement)

        elif isinstance(node, AssignmentNode):
            value = self.evaluate(node.value)
            self.environment.set_variables( node.variable.name, value )

        elif isinstance(node, FunctionCallNode):
            self.evaluate(node)

    def evaluate(self, node):
        if isinstance(node, NumberNode):
            return node.value
        
        elif isinstance(node, StringNode):
            return node.value
        
        elif isinstance(node, VariableNode):
            return self.environment.get_variable(node.name)
        
        elif isinstance(node, FunctionCallNode):
            evaluated_arguments = [
                self.evaluate(arg)
                for arg in node.arguments
            ]
            
            if node.name == "load":
                return self.execute_load(evaluated_arguments)
            
            elif node.name == "show":
                return self.execute_show(evaluated_arguments)
            
            elif node.name == "grayscale":
                return self.execute_grayscale(evaluated_arguments)
            
            elif node.name == "save":
                return self.execute_save(evaluated_arguments)
        


    def execute_load(self, arguments):
        path = arguments[0]
        image = load_image(path)
        return image
    
    def execute_save(self, arguments):
        image = arguments[0]
        path = arguments[1]
        save_image(image, path)

    def execute_show(self, arguments):
        
        image = arguments[0]
        show_image(image)

    def execute_grayscale(self,arguments):
        image = arguments[0]
        return grayscale_image(image)
        

if __name__ == "__main__":
    ast = ProgramNode ([
        AssignmentNode(
            VariableNode("img"),
            FunctionCallNode(
                "load",
                [
                    StringNode(
                        "examples/najaf.jpg"
                    )
                ]
            )
        ),
        AssignmentNode(
            VariableNode("gray"),
            FunctionCallNode(
                "grayscale",
                [
                    VariableNode(
                        "img"
                    )
                ]
            )
        ),
        FunctionCallNode(
            "save",
            [
                VariableNode(
                    "gray"
                ),
                StringNode(
                    "gray.jpg"
                )
            ]
        )
        
    ])

    interpreter = Interpreter()
    interpreter.execute(ast)
    #print(interpreter.environment)