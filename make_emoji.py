
import argparse # accept command-line inputs like --name and --msg.
from emoji import emojize # convert emoji name to emoji character.
from rich import print # print the result in a nice format.


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Print a chosen emoji and optional message from the command line."
    )
    parser.add_argument(
        "--name",
        default=":rocket:",
        help="Emoji name in alias format (e.g., ':rocket:', ':smile:').",
    )
    parser.add_argument(
        "--msg",
        default="",
        help="Optional message to display after the emoji.",
    )
    return parser


def render_emoji(name: str, msg: str) -> str:
    """Return the combined emoji + message string."""
    symbol = emojize(name, language="alias")  # keep this line
    output = f"{symbol} {msg}".strip()
    return output


def main() -> int:
    """Parse arguments, render emoji, and print the result."""
    parser = build_parser()
    args = parser.parse_args()

    name = str(args.name)
    msg = str(args.msg)

    result = render_emoji(name, msg)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
