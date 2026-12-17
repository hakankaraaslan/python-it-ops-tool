import argparse
import sys

from opsctl.disk import check_disk


def main():
    parser = argparse.ArgumentParser(prog="opsctl")
    sub = parser.add_subparsers(dest="command", required=True)
    disk = sub.add_parser("check-disk", help="Check disk usage")
    disk.add_argument("--path", default="/")
    disk.add_argument("--threshold", type=int, default=80)
    args = parser.parse_args()

    result = check_disk(args.path, args.threshold)
    print(f"[{result['status']}] {result['path']} used {result['used_pct']}%")
    return 2 if result["status"] == "CRITICAL" else 0


if __name__ == "__main__":
    sys.exit(main())
