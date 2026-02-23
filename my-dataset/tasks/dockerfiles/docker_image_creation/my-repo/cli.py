# Base CLI with no `export` command implemented

def main(argv):
    if not argv:
        print("usage: cli <command>")
        return 1
    cmd = argv[0]
    if cmd == "help":
        print("usage: cli <command>")
    return 0
