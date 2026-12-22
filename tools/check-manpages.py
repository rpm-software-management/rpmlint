#!/usr/bin/python3

# Check the manual pages against the options the code actually defines.
#
# The pages in docs/ are written by hand, so they drift: an option gets
# added to cli.py and nobody touches the page, or a page keeps describing
# a switch that was renamed or dropped. This walks the add_argument calls
# in rpmlint/cli.py and compares them with the options each page mentions,
# in both directions.
#
# Run it from anywhere; it locates the tree relative to this file.

import ast
from pathlib import Path
import re
import sys


# Options every argparse parser provides implicitly, so cli.py never
# declares them but a page is still right to document them.
IMPLICIT = {'-h', '--help'}

# A bare '--' is the end-of-options marker, not an option.
NOT_AN_OPTION = {'--'}


def parsers_in(path):
    """Map prog name -> set of option strings declared for it in path."""
    tree = ast.parse(path.read_text())
    found = {}

    for func in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
        prog = None
        for call in ast.walk(func):
            if not isinstance(call, ast.Call):
                continue
            name = getattr(call.func, 'id', None) or getattr(call.func, 'attr', None)
            if name != 'ArgumentParser':
                continue
            for kw in call.keywords:
                if kw.arg == 'prog' and isinstance(kw.value, ast.Constant):
                    prog = kw.value.value
        if prog is None:
            continue

        opts = set(IMPLICIT)
        for call in ast.walk(func):
            if not isinstance(call, ast.Call):
                continue
            if getattr(call.func, 'attr', None) != 'add_argument':
                continue
            for arg in call.args:
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    if arg.value.startswith('-'):
                        opts.add(arg.value)
        found[prog] = opts

    return found


def options_in(page):
    """Return the set of option strings a troff page mentions."""
    # troff writes a literal hyphen as \- and may break a line with \%.
    plain = page.read_text().replace('\\-', '-').replace('\\%', '')
    # Reject a match that continues a word, a hyphenated word, or a glob
    # such as *-rpmlintrc, which is a file name rather than an option.
    found = set(re.findall(r'(?<![\w*-])(--?[A-Za-z][\w-]*)', plain))
    return found - NOT_AN_OPTION


def main():
    root = Path(__file__).resolve().parent.parent
    declared = parsers_in(root / 'rpmlint' / 'cli.py')

    if not declared:
        print('error: found no ArgumentParser(prog=...) in rpmlint/cli.py')
        return 1

    failed = False
    for prog in sorted(declared):
        page = root / 'docs' / f'{prog}.1'
        if not page.is_file():
            print(f'{prog}: error: {page.relative_to(root)} is missing')
            failed = True
            continue

        expected = declared[prog]
        documented = options_in(page)

        undocumented = sorted(expected - documented)
        unknown = sorted(documented - expected)

        print(f'{prog}: {len(expected)} options declared, '
              f'{len(documented)} mentioned in {page.relative_to(root)}')
        if undocumented:
            failed = True
            print(f'  not documented: {", ".join(undocumented)}')
        if unknown:
            failed = True
            print(f'  documented but not declared: {", ".join(unknown)}')
        if not undocumented and not unknown:
            print('  every option matches')

    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
