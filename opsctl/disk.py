import shutil


def check_disk(path="/", threshold=80):
    """Return disk usage percent for path and OK/CRITICAL status."""
    usage = shutil.disk_usage(path)
    used_pct = round(usage.used / usage.total * 100, 1)
    status = "CRITICAL" if used_pct >= threshold else "OK"
    return {"path": path, "used_pct": used_pct, "status": status}
