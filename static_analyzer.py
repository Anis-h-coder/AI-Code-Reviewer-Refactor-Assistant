import ast
from radon.complexity import cc_visit
from radon.metrics import mi_visit

def analyze_static(code):
    tree = ast.parse(code)

    functions = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    classes = [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]

    complexity = cc_visit(code)
    avg_complexity = sum(c.complexity for c in complexity) / len(complexity) if complexity else 0
    maintainability = mi_visit(code, True)

    return {
        "functions": functions,
        "classes": classes,
        "avg_complexity": avg_complexity,
        "maintainability": maintainability
    }