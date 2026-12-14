import argparse

parser = argparse.ArgumentParser(
    description="A simple directory tree generator",
    epilog="Created with Python."
)

parser.add_argument("folder",help="Target directory")

parser.add_argument("--version", action="version", version="Directory Tree 1.0.0")

parser.add_argument("--hidden", action="store_true", help="Show hidden files and folders")
parser.add_argument("--noval", action="store_true", help="owner name")
parser.add_argument("--max-depth", type=int, default=3, help="maximum directory depth")


args = parser.parse_args()

if args.folder:
    print("hihu")
if args.hidden:
    print("------")
if args.noval:
    print("the owner is Noval")