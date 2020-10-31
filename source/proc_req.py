#!/usr/bin/env python3

# Copyright © 2020 API MixMaster LLC. All rights reserved.
import os
import sys


def main():
    arg_str = " ".join(sys.argv)
    print("proc_req was passed: ")
    print(f"env_vars {os.environ} ")
    print(f"argv {arg_str}")


if __name__ == "__main__":
    main()
