import difflib

def generate_diff(original, refactored):
    diff = difflib.unified_diff(
        original.splitlines(),
        refactored.splitlines(),
        lineterm=""
    )
    return "\n".join(diff)