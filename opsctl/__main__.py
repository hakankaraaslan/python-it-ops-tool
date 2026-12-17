import argparse
import sys

from opsctl.disk import check_disk
from opsctl.logscan import scan_log
from opsctl.system import check_load, check_mem

EXIT_CODES = {"OK": 0, "WARNING": 1, "CRITICAL": 2}


def main():
    parser = argparse.ArgumentParser(prog="opsctl")
    sub = parser.add_subparsers(dest="command", required=True)

    disk = sub.add_parser("check-disk", help="Check disk usage")
    disk.add_argument("--path", default="/")
    disk.add_argument("--threshold", type=int, default=80)

    log = sub.add_parser("scan-log", help="Count ERROR/WARN lines in a log")
    log.add_argument("path")

    mem = sub.add_parser("check-mem", help="Check memory usage")
    mem.add_argument("--threshold", type=int, default=90)

    load = sub.add_parser("check-load", help="Check load average per core")
    load.add_argument("--threshold", type=float, default=1.0)

    args = parser.parse_args()

    if args.command == "check-disk":
        r = check_disk(args.path, args.threshold)
        print(f"[{r['status']}] {r['path']} used {r['used_pct']}%")
    elif args.command == "scan-log":
        r = scan_log(args.path)
        print(f"[{r['status']}] {r['path']} ERROR={r['ERROR']} WARN={r['WARN']}")
    elif args.command == "check-mem":
        r = check_mem(args.threshold)
        print(f"[{r['status']}] memory used {r['used_pct']}%")
    else:
        r = check_load(args.threshold)
        print(f"[{r['status']}] load per core {r['per_core']}")
    return EXIT_CODES[r["status"]]


if __name__ == "__main__":
    sys.exit(main())
