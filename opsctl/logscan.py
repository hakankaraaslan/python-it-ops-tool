def scan_log(path):
    """Count ERROR and WARN lines in a log file."""
    counts = {"ERROR": 0, "WARN": 0}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            for level in counts:
                if level in line:
                    counts[level] += 1
    if counts["ERROR"]:
        status = "CRITICAL"
    elif counts["WARN"]:
        status = "WARNING"
    else:
        status = "OK"
    return {"path": path, **counts, "status": status}
