def main(argv):
    # minimal CLI with `export` subcommand
    if len(argv) < 2:
        print("usage: cli <command>")
        return 1
    cmd = argv[1]
    if cmd == "run":
        print("running")
        return 0
    if cmd == "export":
        if len(argv) < 3:
            print("usage: cli export <path>")
            return 2
        path = argv[2]
        try:
            import json
            data = {"repo": "my-repo", "status": "exported"}
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(data, fh)
            print(f"exported to {path}")
            return 0
        except Exception as e:
            print("export failed:", e)
            return 3
    print("unknown command")
    return 2
