import sys, json

def parse():
    # Very small parser: map pytest exit code to simple JSON
    rc = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    out = {"exit_code": rc}
    print(json.dumps(out))

if __name__ == '__main__':
    parse()
