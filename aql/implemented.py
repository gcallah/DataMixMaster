from aql.obj import AQLProg


def implemented(prog):
    if not isinstance(prog, AQLProg):
        return False
    else:
        return True


def main():
    prog = AQLProg("Empty program!", {}, [])
    print(implemented(prog))


if __name__ == "__main__":
    main()
