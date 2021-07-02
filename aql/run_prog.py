import sys
import aql.parse as prs
import aql.implemented as impl


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    prog = prs.parse_aql(yaml_text)
    prog.pretty_print()
    if impl.implemented(prog):
        ds = prog.exec()
        print(ds)
    else:
        print(f"{prog=} not implemented")


if __name__ == "__main__":
    main()
