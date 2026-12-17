import os


def parse_meminfo(text):
    """Parse /proc/meminfo content into {key: kB}."""
    info = {}
    for line in text.splitlines():
        key, value = line.split(":", 1)
        info[key] = int(value.split()[0])
    return info


def check_mem(threshold=90, path="/proc/meminfo"):
    with open(path) as f:
        info = parse_meminfo(f.read())
    total, avail = info["MemTotal"], info["MemAvailable"]
    used_pct = round((total - avail) / total * 100, 1)
    status = "CRITICAL" if used_pct >= threshold else "OK"
    return {"used_pct": used_pct, "status": status}


def check_load(threshold=1.0):
    """1-min load average per CPU core; >= 1.0 means CPUs are saturated."""
    per_core = round(os.getloadavg()[0] / os.cpu_count(), 2)
    status = "CRITICAL" if per_core >= threshold else "OK"
    return {"per_core": per_core, "status": status}
