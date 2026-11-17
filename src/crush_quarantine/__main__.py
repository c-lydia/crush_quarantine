"""Emergency terminal quarantine: python -m crush_quarantine 'so cute'."""

import argparse
from typing import Optional, Sequence

from .crush_shield import CrushShield


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(
        description="Quarantine a crush. Your deadlines believe in you."
    )
    parser.add_argument("message", nargs="+", help="message to inspect")
    parser.add_argument("--target", default="You Know Who", help="name for the shield")
    parser.add_argument(
        "--chaos", action="store_true", help="enable a 1%% random false-alarm chance"
    )
    parser.add_argument(
        "--reply-mode", choices=("neutral", "busy", "ghost"), default="neutral"
    )
    args = parser.parse_args(argv)
    shield = CrushShield(args.target, chaos=args.chaos, reply_mode=args.reply_mode)
    shield.deploy()
    shield.respond_to_message(" ".join(args.message))
    print(shield.history()[-1])
    print(shield.meter.status())


if __name__ == "__main__":
    main()
