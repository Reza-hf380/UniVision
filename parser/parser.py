from lark import Lark

with open ("grammer/grammer.lark", "r") as file:
    grammer = file.read()

parser = Lark(grammer)

with open("examples/test_all.uv", "r") as file:
    code = file.read()

tree = parser.parse(code)
print(tree.pretty())