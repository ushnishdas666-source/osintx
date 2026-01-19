import argparse
from osintphone.core.analyzer import analyze

def run():
    parser = argparse.ArgumentParser(
        description="OSINT Framework (Public Data Only)"
    )

    parser.add_argument(
        "-u", "--username",
        required=True,
        help="Target username"
    )

    parser.add_argument(
        "-p", "--platforms",
        nargs="*",
        help="Platforms: instagram github telegram"
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Scan all platforms"
    )

    args = parser.parse_args()
    analyze(args.username, args.platforms, args.all)
