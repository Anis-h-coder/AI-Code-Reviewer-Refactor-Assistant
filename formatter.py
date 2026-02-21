import black

def format_code(code):
    try:
        return black.format_str(code, mode=black.FileMode())
    except:
        return code