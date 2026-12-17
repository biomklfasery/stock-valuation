import argparse
from .core import dcf_value, margin_of_safety

def main(argv=None):
    p = argparse.ArgumentParser(prog="stock-valuation")
    sub = p.add_subparsers(dest="cmd")
    d = sub.add_parser("dcf", help="discounted cash flow intrinsic value")
    d.add_argument("--fcf", type=float, required=True)
    d.add_argument("--growth", type=float, default=0.08)
    d.add_argument("--years", type=int, default=10)
    d.add_argument("--discount", type=float, default=0.09)
    d.add_argument("--terminal", type=float, default=0.025)
    d.add_argument("--shares", type=float, required=True)
    d.add_argument("--price", type=float, default=0.0)
    args = p.parse_args(argv)
    if args.cmd == "dcf":
        out = dcf_value(args.fcf, args.growth, args.years, args.discount, args.terminal, args.shares)
        print("Intrinsic value per share: $%s" % out["per_share"])
        if args.price:
            print("Margin of safety at $%s: %s%%" % (args.price, margin_of_safety(args.price, out["per_share"])))
    else:
        p.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
