import operator


class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name, function):
        if not callable(function):
            raise ValueError("Tool must be callable")
        self.tools[name] = function

    def execute(self, name, **kwargs):
        if name not in self.tools:
            raise ValueError(f"Unknown tool: {name}")
        return self.tools[name](**kwargs)

    def available(self):
        return sorted(self.tools)


def calculator(a, b, operation):
    operations = {
        "add": operator.add,
        "subtract": operator.sub,
        "multiply": operator.mul,
        "divide": operator.truediv
    }

    if operation not in operations:
        raise ValueError("Unsupported operation")

    return operations[operation](a, b)


def analyze_text(text):
    return {
        "words": len(text.split()),
        "characters": len(text),
        "lines": len(text.splitlines())
    }


def default_registry():
    registry = ToolRegistry()
    registry.register("calculator", calculator)
    registry.register("analyze_text", analyze_text)
    return registry
