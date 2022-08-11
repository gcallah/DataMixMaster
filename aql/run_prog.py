import sys
import aql.parse as prs


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    prog = prs.parse_aql(yaml_text)
    ds = prog.exec()
    print(ds)


if __name__ == "__main__":
    main()
