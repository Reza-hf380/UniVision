from runtime.image_operations import (
    load_image,
    show_image,
    save_image,
    grayscale_image,
    resize_image,
    rotate_image,
    crop_image,
    blur_image,
    brightness_image,
    contrast_image,
    sharpen_image,
    edge_detect_image,
    threshold_image)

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
        self.environment = (RuntimeEnvironment())

        self.functions = {
            "load": self.execute_load,
            "show": self.execute_show,
            "save": self.execute_save,
            "grayscale": self.execute_grayscale,
            "resize": self.execute_resize,
            "rotate": self.execute_rotate,
            "crop": self.execute_crop,
            "blur": self.execute_blur,
            "brightness": self.execute_brightness,
            "contrast": self.execute_contrast,
            "sharpen": self.execute_sharpen,
            "edge_detect": self.execute_edge_detect,
            "threshold": self.execute_threshold
        }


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
            
            function = self.functions[node.name]
            return function(evaluated_arguments)

            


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
    
    def execute_resize(self, arguments):
        image = arguments[0]
        width = arguments[1]
        height = arguments[2]
        return resize_image(image, width, height)
    
    def execute_rotate(self, arguments):
        image = arguments[0]
        angle = arguments[1]
        return rotate_image(image, angle)
    
    def execute_crop(self, arguments):
        image = arguments[0]
        x = arguments[1]
        y = arguments[2]
        width = arguments[3]
        height = arguments[4]
        return crop_image(image, x, y, width, height)
    
    def execute_blur(self, arguments):
        image = arguments[0]
        return blur_image(image)
    
    def execute_brightness(slef, arguments):
        image = arguments[0]
        factor = arguments[1]
        return brightness_image(image,factor)
    
    def execute_contrast(self, arguments):
        image = arguments[0]
        factor = arguments[1]
        return contrast_image(image, factor)
    
    def execute_sharpen(self, arguments):
        image = arguments[0]
        factor = arguments[1]
        return sharpen_image(image, factor)
    
    def execute_edge_detect(self, arguments):
        image = arguments[0]
        return edge_detect_image(image)
    
    def execute_threshold(self, arguments):
        image = arguments[0]
        value = arguments[1]
        return threshold_image(image, value)
        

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
            VariableNode("th"),
            FunctionCallNode(
                "threshold",
                [
                    VariableNode("img"),
                    NumberNode(128)
                    

                    
                ]
            )
        ),
        FunctionCallNode(
            "save",
            [
                VariableNode(
                    "th"
                ),
                StringNode(
                    "threshold.jpg"
                )
            ]
        )
        
    ])

    interpreter = Interpreter()
    interpreter.execute(ast)
    print(interpreter.environment)