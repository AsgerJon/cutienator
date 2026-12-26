"""
TestRitualsAgree reads every class file, sigil file and ritual file, and
compares what the three say of each ritual: how many things it takes, and in
which order the arguments go on. Nothing of Qt is called, so it holds for the
rituals no machine here can run as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import glob
import json
import os
import re
from typing import Dict, Iterator, List, Tuple

from worktoy.work_test import BaseTest

import cutienator

ROOT = os.path.dirname(os.path.abspath(cutienator.__file__))
#  A stub calls it, and Qt's own is private: HTTP is deferred (P60).
DEFERRED = frozenset((
    'ritual_ZN11QHttpServer12sendResponseEO19QHttpServerResponse'
    'RK18QHttpServerRequestO20QHttpServerResponder',))
#  Those written by hand take their arguments as their writer chose to.
CHOSEN = 'ritual_cute', 'ritual_callback'


class TestRitualsAgree(BaseTest):
  """The class files, the sigils and the C++."""

  @classmethod
  def setUpClass(cls) -> None:
    """Reads the sigils: how many things each ritual takes, by the part."""
    super().setUpClass()
    cls.sigils = dict()  # type: Dict[str, Dict[str, int]]
    for path in cls.findFiles('occult/rituals', '.json'):
      with open(path, encoding='utf-8') as file:
        found = json.load(file).get('sigils', {})
      for name, sigil in found.items():
        homes = cls.sigils.setdefault(name, {})
        homes[cls.findPart(path)] = len(sigil) - 1

  @staticmethod
  def findFiles(folder: str, ending: str) -> List[str]:
    """Gives the files below a folder of cutienator."""
    return sorted(glob.glob(os.path.join(
        ROOT, *folder.split('/'), '**', '*' + ending), recursive=True))

  @staticmethod
  def findPart(path: str) -> str:
    """Gives the part of Qt a ritual file is of."""
    return os.path.basename(os.path.dirname(path))[:-len('Rituals')]

  @staticmethod
  def splitList(text: str) -> List[str]:
    """Gives the arguments of a function of C++, each as it is written."""
    out, level, part = [], 0, ''
    for letter in '%s,' % re.sub(r'\d+ < \d+', '', text):
      level += {'<': 1, '(': 1, '{': 1, '>': -1, ')': -1, '}': -1}.get(
          letter, 0)
      if letter == ',' and not level:
        out.append(part.strip())
        part = ''
      else:
        part += letter
    return [each for each in out if each and each != 'void']

  @staticmethod
  def findEnd(text: str, start: int, opening: str, closing: str) -> int:
    """Gives the place behind the bracket that closes the one before
    'start'."""
    level, place = 1, start
    while level:
      level += {opening: 1, closing: -1}.get(text[place], 0)
      place += 1
    return place

  @classmethod
  def readRituals(
      cls, path: str) -> Iterator[Tuple[str, List[str], str]]:
    """Gives each ritual of a file: its name, what it takes and its body."""
    with open(path, encoding='utf-8') as file:
      text = re.sub(r'//.*', '', file.read())
    for found in re.finditer(
        r'extern "C"[^(){};]*?\b(ritual_\w+)\s*\(', text):
      end = cls.findEnd(text, found.end(), '(', ')')
      body = text.find('{', end)
      if body < 0 or text[end:body].strip() not in ('', 'noexcept'):
        #  Declared here, and written elsewhere.
        continue
      yield (found.group(1), cls.splitList(text[found.end():end - 1]),
             text[body:cls.findEnd(text, body + 1, '{', '}')])

  def test_sigils(self) -> None:
    """Every ritual has a sigil, which counts what it takes; and one
    RitualGenerator wrote uses all of it, in the order it is declared."""
    count, wrong = 0, []
    for path in self.findFiles('occult/rituals', '.cpp'):
      part = self.findPart(path)
      for name, takes, body in self.readRituals(path):
        count += 1
        if self.sigils.get(name, {}).get(part, None) != len(takes):
          wrong.append('%s of %s takes %d' % (name, part, len(takes)))
        if not name.startswith('ritual_Z'):
          continue
        words = [found.group(1) for found in (re.search(
            r'\(\s*\*\s*(\w+)\s*\)|$', each) for each in takes)]
        words = [word or re.search(r'(\w*)\W*$', each).group(1)
                 for word, each in zip(words, takes)]
        places = [[found.start() for found in re.finditer(
            r'\b%s\b' % word, body)]
                  for word in words if word and word != 'self']
        if not all(places) or not any(
            [each[at] for each in places] == sorted(
                each[at] for each in places) for at in (0, -1)):
          wrong.append('%s of %s: another order' % (name, part))
    self.assertEqual(wrong, [])
    self.assertGreater(count, 80000)

  @staticmethod
  def readCalls(path: str) -> Iterator[Tuple[ast.FunctionDef, ast.Call,
                                             int]]:
    """Gives each call of a ritual by its name: the function it is in, the
    call, and the place of the name among what is handed over."""
    with open(path, encoding='utf-8') as file:
      tree = ast.parse(file.read())
    for holder in ast.walk(tree):
      if not isinstance(holder, ast.ClassDef):
        continue
      for function in holder.body:
        if not isinstance(function, ast.FunctionDef):
          continue
        for call in ast.walk(function):
          if not isinstance(call, ast.Call) or not isinstance(
              call.func, ast.Attribute) or call.func.attr not in (
              'call', 'callFrom'):
            continue
          for at, each in enumerate(call.args[:2]):
            if isinstance(each, ast.Constant) and isinstance(
                each.value, str) and each.value.startswith('ritual_'):
              yield function, call, at
              break

  def test_class_files(self) -> None:
    """Every ritual a class file names is there and gets as much as it
    takes, and the arguments go on in the order the function has them."""
    count, wrong = 0, []
    for path in self.findFiles('', '.py'):
      short = os.path.relpath(path, ROOT).replace(os.sep, '/')
      if not short.startswith('Qt'):
        continue
      for function, call, at in self.readCalls(path):
        name, handed = call.args[at].value, call.args[at + 1:]
        where = '%s:%d %s' % (short, call.lineno, name)
        if name in DEFERRED or any(
            isinstance(each, ast.Starred) for each in handed):
          continue
        count += 1
        homes = self.sigils.get(name, {})
        #  'uglySide.call' hands over the address of the object itself.
        if len(handed) + (call.func.attr == 'call') not in homes.values():
          wrong.append('%s gets %d, and takes %s' % (
              where, len(handed), [*homes.values()]))
        names = [each.arg for each in function.args.args]
        order = [next((one.id for one in ast.walk(each) if isinstance(
            one, ast.Name) and one.id in names[1:]), '') for each in handed]
        order = [*dict.fromkeys(filter(None, order))]
        if not name.startswith(CHOSEN) and order != [
            each for each in names if each in order]:
          wrong.append('%s: another order, %s' % (where, order))
    self.assertEqual(wrong, [])
    self.assertGreater(count, 57000)
