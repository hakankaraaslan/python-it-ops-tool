import argparse
import sys

from opsctl.disk import check_disk
from opsctl.logscan import scan_log

EXIT_CODES = {"OK": 0, "WARNING": 1, "CRITICAL": 2}


def main():
    parser = argparse.ArgumentParser(prog="opsctl")
    sub = parser.add_subparsers(dest="command", required=True)

    disk = sub.add_parser("check-disk", help="Check disk usage")
    disk.add_argument("--path", default="/")
    disk.add_argument("--threshold", type=int, default=80)

    log = sub.add_parser("scan-log", help="Count ERROR/WARN lines in a log")
    log.add_argument("path")

    args = parser.parse_args()

    if args.command == "check-disk":
        r = check_disk(args.path, args.threshold)
        print(f"[{r['status']}] {r['path']} used {r['used_pct']}%")
    else:
        r = scan_log(args.path)
        print(f"[{r['status']}] {r['path']} ERROR={r['ERROR']} WARN={r['WARN']}")
    return EXIT_CODES[r["status"]]


if __name__ == "__main__":
    sys.exit(main())
