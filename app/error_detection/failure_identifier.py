import re

DEFAULT_SEVERITY_RULES = {
    "CRITICAL": [r"CRITICAL", r"FATAL", r"PANIC"],
    "EXCEPTION": [r"Exception", r"Error", r"Traceback"],
    "WARN": [r"WARN", r"WARNING"],
    "INFO": [r"INFO"]
}

def classify_entries(log_stream):
    """
    Consumes a dictionary stream from the parser and appends a severity classification.
    """
    # Precompile the lists of patterns for speed
    compiled_rules = {
        level: [re.compile(p, re.IGNORECASE) for p in patterns]
        for level, patterns in DEFAULT_SEVERITY_RULES.items()
    }
    
    for item in log_stream:
        line = item["line"]
        matched_level = "UNKNOWN"
        
        for level, patterns in compiled_rules.items():
            if any(pattern.search(line) for pattern in patterns):
                matched_level = level
                break
                
        yield {
            "message": line,
            "level": matched_level,
            "source": item["source"]
        }
