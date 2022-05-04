from aql.aql_entities import AQLProg


def implemented(prog: AQLProg):
    """
    Runs a series of checks to determine if a the given AQL program is
    implemented.
    """
    for check in checks:
        if not check(prog):
            return False
    return True


def _is_aql_prog(prog: AQLProg):
    """
    Asserts that the argument is an AQL Program.
    """
    return isinstance(prog, AQLProg)


checks = [_is_aql_prog]


def main():
    prog = AQLProg("Empty program!", {}, [])
    print(implemented(prog))


if __name__ == "__main__":
    main()
