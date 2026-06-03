class SymbolTable:
    
    def __init__(self):
        self.symbols = {}

    def define(self, name, value=None):
        self.symbols[name] = value

    def exists(self, name):
        return name in self.symbols
    
    def get(self, name):
        return self.symbols.get(name)
    
    def __repr__(self):
        return (
            f"SymbolTable("
            f"{self.symbols})"
        )