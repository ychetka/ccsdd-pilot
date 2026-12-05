#!/usr/bin/env python3
"""Contour pilot hello-world — extended with configurable greeting."""
import sys


def greet(name="contour", punctuation="!"):
    return f"hello, {name}{punctuation}"


def main(argv):
    name = argv[1] if len(argv) > 1 else "contour"
    print(greet(name))


if __name__ == "__main__":
    main(sys.argv)
