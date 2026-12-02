"""Counts the stubs of a written package by reason.

  python count_stubs.py OUT [DETAIL]

OUT is the folder holding the parts (QtCore, QtGui, ...). Each stub is
a staticmethod whose body raises NotImplementedError; each function of
Qt its docstring names counts once, by the reason after its colon.
Public and private go by the class heading ('Qt means X to be private').
Names: each 'def' that is not a dunder helper counts, as the earlier
counting did roughly. DETAIL, when given, is a file to write each
stubbed function line into, as 'pub|priv<TAB>reason group<TAB>
part/file<TAB>info'.
"""
from __future__ import annotations

import collections
import os
import re
import sys

DEF = re.compile(r'^  def (\w+)\(', re.M)
STUB = re.compile(
    r'^  @staticmethod\n  def (\w+)\(\*__, \*\*_\) -> Never:\n'
    r'    """(.*?)"""', re.M | re.S)
ITEM = re.compile(r"Qt's '(.*?)': (.*?)\.(?=\s*(?:- )?Qt's '|\s*$)", re.S)

REASON_GROUPS = [
    ('enum with no class', r'whose class cannot be named'),
    ('pointer to numbers (buffer)', r'address of numbers|GLvoid|'
     r"'void'|'unsigned char'|GLchar|GLintptr|'const void"),
    ('C char', r'single letter'),
    ('no cute class yet', r'no cute class yet'),
    ('Python cannot pass it yet', r'no way to (hand over|take) yet|'
     r"binding of Qt's properties|an iterator of C\+\+"),
    ('hidden: vtable/moc/static', r'vtable|moc|static data|keeps'),
    ('hidden: code needs own .cpp', r'own \.cpp|its own file|'
     r'defined in a \.cpp|inline in'),
    ('compiler refused', r'compiler refuse|refused by the compiler|'
     r'the compiler'),
]


def reasonGroupOf(reason: str) -> str:
  """The first reason group whose words the reason of a stub has."""
  for name, pattern in REASON_GROUPS:
    if re.search(pattern, reason):
      return name
  return 'other'


def main() -> None:
  out = sys.argv[1]
  detail = open(sys.argv[2], 'w') if len(sys.argv) > 2 else None
  names = collections.Counter()
  stubs = {'pub': collections.Counter(), 'priv': collections.Counter()}
  for part in sorted(os.listdir(out)):
    folder = os.path.join(out, part)
    if not part.startswith('Qt') or not os.path.isdir(folder):
      continue
    for stem in sorted(os.listdir(folder)):
      if not stem.endswith('.py') or stem.startswith('__'):
        continue
      with open(os.path.join(folder, stem)) as file:
        text = file.read()
      side = 'priv' if 'Qt means ' in text[:1500] else 'pub'
      names[side] += len(set(DEF.findall(text)))
      for name, doc in STUB.findall(text):
        doc = ' '.join(doc.split())
        if doc.startswith('- '):
          doc = doc[2:]
        items = re.split(r" - (?=Qt's ')", doc)
        for item in items:
          found = re.match(r"Qt's '(.*?)': (.*)$", item)
          if found is None:
            continue
          reason = found.group(2)
          group = reasonGroupOf(reason)
          stubs[side][group] += 1
          if detail:
            detail.write('%s\t%s\t%s/%s\t%s\t%s\n' % (
                side, group, part, stem, found.group(1), reason))
  for side in ('pub', 'priv'):
    total = sum(stubs[side].values())
    print('%s: %d names (defs), %d stubbed functions' % (
        side.upper(), names[side], total))
    for group, count in stubs[side].most_common():
      print('  %6d %s' % (count, group))


if __name__ == '__main__':
  main()
