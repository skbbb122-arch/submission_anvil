import sys, json
def parse():
    rc = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    print(json.dumps({"exit_code": rc}))
if __name__ == '__main__':
    parse()
