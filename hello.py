#!/usr/bin/env python3
"""Contour pilot hello-world — extended with configurable greeting."""
import sys


def greet(name="contour", punctuation="!", shout=False):
    msg = f"hello, {name}{punctuation}"
    return msg.upper() if shout else msg


def main(argv):
    name = argv[1] if len(argv) > 1 else "contour"
    shout = "--shout" in argv
    print(greet(name, shout=shout))


if __name__ == "__main__":
    main(sys.argv)
