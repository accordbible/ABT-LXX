#!/usr/bin/env python3
"""CLI: build_notes.py <TYPE> check|apply"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import notes_lib as nl


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: build_notes.py <F|X|G|V|D|E|H|B|P> check|apply")
    prefix, mode = sys.argv[1], sys.argv[2]
    if prefix not in nl.TYPES:
        sys.exit(f"unknown type {prefix}")
    d = f"{nl.NOTES}/{prefix}"
    en = f"{d}/en"
    tc = f"{d}/tc"
    if not os.path.isdir(en):
        sys.exit(f"no en/ dir at {en}")
    nl.check_type(prefix, en, tc, apply_mode=(mode == "apply"))


if __name__ == "__main__":
    main()
