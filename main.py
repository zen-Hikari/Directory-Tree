import pathlib
import argparse

def scan_directory(folder, prefix="",level=0, max_depth=15):
    if level >= max_depth:
        return
    items = list(folder.iterdir())
    for index, item in enumerate(items):
        is_last  = index == len(items) - 1
        if is_last:
            branch = "└──"
            next_prefix = prefix + "    "  
        else:
            branch = "├──"
            next_prefix = prefix + "│   "
            
        name = item.name
        if item.is_dir():
            name += "/"
        print(prefix + branch + name)
        
        if item.is_dir():
            scan_directory(item, next_prefix, level + 1, max_depth=max_depth)

#argsparse            
parser = argparse.ArgumentParser(description="A simple directory tree generator")
parser.add_argument("folder", help="Target Directory")
parser.add_argument("--max-depth", type=int, default=15, help="maximum directory depth, default=15")
args = parser.parse_args()

#dir target           
folder = pathlib.Path(args.folder)

scan_directory(folder, max_depth=args.max_depth)





        


