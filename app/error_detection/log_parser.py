import re
from pathlib import Path

def parse_logs(file_path, error_patterns=None):
    """
    Stream log lines from a file, optionally filtering for error patterns.
    """
    compiled_patterns = [re.compile(p) for p in error_patterns] if error_patterns else []
    path = Path(file_path)
    try:
        with path.open("r", encoding="utf-8", errors="replace") as file:
            for line in file:
                stripped_line = line.strip()
                if compiled_patterns:
                    for pattern in compiled_patterns:
                        if pattern.search(stripped_line):
                            yield {"line": stripped_line, "source": path.name}
                            break
                else:
                    yield {"line": stripped_line, "source": path.name}
    except FileNotFoundError:
        raise FileNotFoundError(f"Log file not found: {file_path}")
    except Exception as e:
        raise RuntimeError(f"Error reading log file: {e}")
