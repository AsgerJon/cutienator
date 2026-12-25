"""Counts the stubs of a written package by reason.

  python count_stubs.py OUT [DETAIL]

OUT is the folder holding the parts (QtCore, QtGui, ...). Each stub is
a staticmethod whose body raises NotImplementedError, in a class of the
file or in a class inside one, however deep, as
'QMetaObject.SuperData.link'; each function of Qt its docstring names
counts once, by the reason after its colon. Public and private go by
the class heading ('Qt means X to be private'). Names: each name a
'def' at any indent gives, once in a file, counts, as the earlier
counting did roughly. DETAIL, when given, is a file to write each
stubbed function line into, as 'pub|priv<TAB>reason group<TAB>
part/file<TAB>info'.
"""
from __future__ import annotations

import collections
import os
import re
import sys
from typing import Optional, TextIO

DEF = re.compile(r'^ +def (\w+)\(', re.M)
#  A stub at the indent of any class, the 'def' at that of its decorator:
#  one of a class inside another is indented further.
STUB = re.compile(
    r'^(?P<indent> +)@staticmethod\n'
    r'(?P=indent)def (?P<name>\w+)\(\*__, \*\*_\) -> Never:\n'
    r' +"""(?P<doc>.*?)"""', re.M | re.S)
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
  """Counts the stubs of OUT, and writes DETAIL where it is given."""
  detail = open(sys.argv[2], 'w') if len(sys.argv) > 2 else None
  try:
    _count(sys.argv[1], detail)
  finally:
    if detail is not None:
      detail.close()


def _count(out: str, detail: Optional[TextIO]) -> None:
  """Counts the stubs of the parts in 'out', and writes the line of
  each stubbed function into 'detail' where it is given."""
  names = collections.Counter()
  stubs = {'pub': collections.Counter(), 'priv': collections.Counter()}
  for part in sorted(os.listdir(out)):
    folder = os.path.join(out, part)
    if not part.startswith('Qt') or not os.path.isdir(folder):
      continue
    #  The classes of a namespace lie in a package of their own inside, as
    #  'QtQmlCompiler/QQmlSA/_pass_manager.py' (2026-12-25).
    stems = sorted(os.path.relpath(os.path.join(at, name), folder)
                   for at, _, names in os.walk(folder) for name in names)
    for stem in stems:
      if not stem.endswith('.py') or os.path.basename(stem).startswith('__'):
        continue
      with open(os.path.join(folder, stem)) as file:
        text = file.read()
      side = 'priv' if 'Qt means ' in text[:1500] else 'pub'
      names[side] += len(set(DEF.findall(text)))
      for stub in STUB.finditer(text):
        doc = ' '.join(stub.group('doc').split())
        if doc.startswith('- '):
          doc = doc[2:]
        items = re.split(r" - (?=Qt's ')", doc)
        for item in items:
          found = re.match(r"Qt's '(.*?)': (.*)$", item)
          if found is None:
            #  A stub said otherwise would not be counted at all.
            infoSpec = """The stub '%s' of '%s/%s' names no function of
            Qt as "Qt's 'function': reason": %s"""
            info = infoSpec % (stub.group('name'), part, stem, item[:300])
            raise ValueError(' '.join(info.split()))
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
