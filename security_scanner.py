import subprocess
import tempfile
import json

def scan_security(code):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(code.encode())
        tmp_path = tmp.name

    result = subprocess.run(
        ["bandit", tmp_path, "-f", "json"],
        capture_output=True,
        text=True,
    )

    try:
        data = json.loads(result.stdout)
        return len(data.get("results", []))
    except:
        return 0