"""RitualFinder finds the rituals of a checkout of cutienator by its
files alone: the sigil file that lists a ritual, the ritual file that
defines it, and the cute methods that call it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import glob
import os
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Sigil = Tuple[str, str, int]
  Use = Tuple[str, int, str]


class RitualFinder:
  """
  The rituals of a checkout of cutienator, found by reading its files,
  never by importing it: the checkout CutiePy edits need not be the
  cutienator CutiePy runs on.

  The ritual folder is 'src/cutienator/occult/rituals' under the root
  of the project, or 'cutienator/occult/rituals'; 'findRitualFolder'
  finds it. In it each part of Qt has a folder, as 'QtCoreRituals',
  holding its ritual files, '.cpp', and '.mm' for Objective-C++, each
  with its sigil file beside it, '.json', listing the rituals the file
  defines under 'sigils'. A ritual is a function of C named 'ritual_'
  and the name Qt's function has in the object file.

  'findSigils' gives the sigil files that list a ritual, each with its
  part and the line; 'findRitual' gives where the ritual file defines
  it, the function of Qt it calls, as the comment above it says, and
  the lines '#if' it lies inside; 'findUses' gives the cute methods
  whose code names it. 'findNameAt' and 'findNamesIn' read the names of
  rituals in the code of a cute class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findRitualFolder(root: Optional[str]) -> Optional[str]:
    """Gives the ritual folder of a checkout of cutienator at a root, or
    None where the project is none."""
    if not root:
      return None
    for parts in (('src', 'cutienator'), ('cutienator',)):
      folder = os.path.join(root, *parts, 'occult', 'rituals')
      if os.path.isdir(folder):
        return folder
    return None

  @staticmethod
  def isRitualName(word: Optional[str]) -> bool:
    """Tells whether a word is the name of a ritual."""
    return bool(word) and word.startswith('ritual_') and len(word) > 7

  @staticmethod
  def _getText(node: ast.AST) -> Optional[str]:
    """Gives the text of a constant of text, or None for another node."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
      return node.value
    return None

  @staticmethod
  def _getEnd(node: ast.AST) -> int:
    """Gives the last line of a node, also where Python 3.7 does not
    tell it."""
    end = getattr(node, 'end_lineno', None)
    if end is not None:
      return end
    return max(getattr(child, 'lineno', 0) for child in ast.walk(node))

  @classmethod
  def findNameAt(cls, text: str, line: int, column: int,
                 word: Optional[str] = None) -> Optional[str]:
    """Gives the name of the ritual at a line, from 1, and a column of
    the code of Python: the whole text, where it is split over lines,
    as Python joins texts written one after another; else the word
    there when it is a ritual's, as in a ritual file or a sigil file;
    else None."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      tree = None
    for node in ast.walk(tree) if tree is not None else ():
      value = cls._getText(node)
      if not cls.isRitualName(value):
        continue
      first, last = node.lineno, cls._getEnd(node)
      if not first <= line <= last:
        continue
      if line == first and column < node.col_offset:
        continue
      ending = getattr(node, 'end_col_offset', None)
      if line == last and ending is not None and column > ending:
        continue
      return value
    return word if cls.isRitualName(word) else None

  @classmethod
  def findNamesIn(cls, text: str, line: int) -> List[str]:
    """Gives the names of the rituals the innermost function or class
    around a line of the code of Python names, once each in the order
    written; none where Python cannot read it."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return []
    around = None
    for node in ast.walk(tree):
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.ClassDef)) and (
          node.lineno <= line <= cls._getEnd(node)) and (
          around is None or node.lineno > around.lineno):
        around = node
    if around is None:
      return []
    names = []
    for node in ast.walk(around):
      value = cls._getText(node)
      if cls.isRitualName(value) and value not in names:
        names.append(value)
    return sorted(names, key=lambda name: cls._findFirstLine(around, name))

  @classmethod
  def _findFirstLine(cls, tree: ast.AST, name: str) -> Tuple[int, int]:
    """Gives where a tree first names a ritual."""
    return min((node.lineno, node.col_offset) for node in ast.walk(tree)
               if cls._getText(node) == name)

  @staticmethod
  def findNameAbove(text: str, line: int) -> Optional[str]:
    """Gives the name of the ritual a line, from 1, of a ritual file or a
    sigil file lies in: the nearest ritual defined, or listed, at it or
    above it; None where none is."""
    lines = text.split('\n')
    for number in range(min(line, len(lines)) - 1, -1, -1):
      written = lines[number]
      if written.lstrip().startswith('//'):
        continue
      match = re.search(r'"(ritual_\w+)"\s*:|\b(ritual_\w+)\s*\(',
                        written)
      if match is not None:
        return match.group(1) or match.group(2)
    return None

  @staticmethod
  def findRitualFile(sigilPath: str) -> Optional[str]:
    """Gives the ritual file beside a sigil file, '.cpp' or '.mm'."""
    stem = os.path.splitext(sigilPath)[0]
    for ending in ('.cpp', '.mm'):
      if os.path.isfile(stem + ending):
        return stem + ending
    return None

  @staticmethod
  def guessPart(path: Optional[str]) -> Optional[str]:
    """Gives the part of Qt a file is of by its folder: 'QtCore' for a
    cute class in '.../QtCore/' or a ritual in '.../QtCoreRituals/'."""
    if not path:
      return None
    folder = os.path.basename(os.path.dirname(os.path.abspath(path)))
    if folder.endswith('Rituals'):
      folder = folder[:-len('Rituals')]
    return folder if folder.startswith('Qt') else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIGIL = re.compile(r'"(ritual_\w+)"\s*:')
  DIRECTIVE = re.compile(r'\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b(.*)')

  #  Fallback Variables

  #  Private Variables
  __ritual_folder__ = None
  __sigil_index__ = None
  __part_indexes__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRitualFolder(self) -> str:
    """Gives the ritual folder."""
    return self.__ritual_folder__

  def getOccultFolder(self) -> str:
    """Gives the folder above the ritual folder, where 'summon' puts the
    target files and their files of what it left out."""
    return os.path.dirname(self.__ritual_folder__)

  def getPackageFolder(self) -> str:
    """Gives the folder of the package cutienator, holding the cute
    classes, a folder for each part of Qt."""
    return os.path.dirname(self.getOccultFolder())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, ritualFolder: str) -> None:
    """The rituals of the ritual folder given."""
    if not os.path.isdir(ritualFolder):
      raise NotADirectoryError("No ritual folder at '%s'." % ritualFolder)
    self.__ritual_folder__ = os.path.abspath(ritualFolder)
    self.__part_indexes__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _readSigilFile(cls, path: str) -> Dict[str, int]:
    """Gives each ritual a sigil file lists, with its line, from 1."""
    with open(path, encoding='utf-8') as file:
      text = file.read()
    found = {}
    for match in cls.SIGIL.finditer(text):
      found.setdefault(match.group(1), text.count(
          '\n', 0, match.start()) + 1)
    return found

  def _readPart(self, part: str) -> Dict[str, List[Sigil]]:
    """Gives the index of the sigil files of one part, kept."""
    index = self.__part_indexes__.get(part)
    if index is None:
      index = {}
      folder = os.path.join(self.__ritual_folder__, '%sRituals' % part)
      for path in sorted(glob.glob(os.path.join(folder, '*.json'))):
        for name, line in self._readSigilFile(path).items():
          index.setdefault(name, []).append((part, path, line))
      self.__part_indexes__[part] = index
    return index

  def _readAll(self) -> Dict[str, List[Sigil]]:
    """Gives the index of every sigil file, kept."""
    if self.__sigil_index__ is None:
      index = {}
      pattern = os.path.join(self.__ritual_folder__, '*Rituals')
      for folder in sorted(glob.glob(pattern)):
        part = os.path.basename(folder)[:-len('Rituals')]
        for name, found in self._readPart(part).items():
          index.setdefault(name, []).extend(found)
      self.__sigil_index__ = index
    return self.__sigil_index__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findSigils(self, name: str, part: Optional[str] = None
                 ) -> List[Sigil]:
    """Gives each sigil file that lists a ritual, as (part, path, line):
    those of a part given, where it lists it, else of every part; one
    for most rituals, two for those of a class two parts each have."""
    if part:
      found = self._readPart(part).get(name)
      if found:
        return list(found)
    return list(self._readAll().get(name, ()))

  def findRitual(self, ritualFile: str, name: str
                 ) -> Optional[Dict[str, Any]]:
    """
    Gives where a ritual file defines a ritual, or None where it does
    not: 'line', of the name, from 1; 'column', from 0; 'signature',
    the function of Qt it calls, from the comment above it, '' where
    none is; 'fences', the lines '#if', '#ifdef', '#ifndef', '#elif'
    and '#else' it lies inside, outermost first, an '#elif' or an
    '#else' after the line it answers.
    """
    with open(ritualFile, encoding='utf-8') as file:
      lines = file.read().split('\n')
    pattern = re.compile(r'\b%s\s*\(' % re.escape(name))
    fences = []
    for number, text in enumerate(lines):
      directive = self.DIRECTIVE.match(text)
      if directive is not None:
        kind, rest = directive.group(1), directive.group(2).strip()
        written = '#%s %s' % (kind, rest) if rest else '#%s' % kind
        if kind in ('if', 'ifdef', 'ifndef'):
          fences.append([written])
        elif kind == 'endif' and fences:
          fences.pop()
        elif fences:
          fences[-1].append(written)
        continue
      match = pattern.search(text)
      if match is None or text.lstrip().startswith('//'):
        continue
      signature, above = '', number - 1
      while above >= 0 and not lines[above].startswith('//  '):
        if not lines[above].strip() or above < number - 3:
          above = -1
          break
        above -= 1
      if above >= 0:
        signature = lines[above][4:].strip()
      return {'line': number + 1, 'column': match.start(),
              'signature': signature,
              'fences': [' '.join(stack) for stack in fences]}
    return None

  def findUses(self, name: str, parts: Optional[List[str]] = None
               ) -> List[Use]:
    """Gives each place a cute class names a ritual, as (path, line,
    where), 'where' the class and method, as 'QTimer.isActive': in the
    folders of the parts given, else of every part. A name split over
    lines is found too."""
    package = self.getPackageFolder()
    if parts:
      folders = [os.path.join(package, part) for part in parts]
    else:
      folders = sorted(glob.glob(os.path.join(package, 'Qt*')))
    head = name[:24]
    found = []
    for folder in folders:
      for path in sorted(glob.glob(os.path.join(folder, '*.py'))):
        with open(path, encoding='utf-8') as file:
          text = file.read()
        if head not in text:
          continue
        try:
          tree = ast.parse(text)
        except (SyntaxError, ValueError):
          continue
        for line, where in self._findNamed(tree, name, ''):
          found.append((path, line, where))
    if not found and parts:
      return self.findUses(name)
    return found

  def _findNamed(self, node: ast.AST, name: str, where: str
                 ) -> List[Tuple[int, str]]:
    """Gives the lines a tree names a ritual on, each with the class and
    function it lies in."""
    found = []
    for child in ast.iter_child_nodes(node):
      if isinstance(child, (ast.ClassDef, ast.FunctionDef,
                            ast.AsyncFunctionDef)):
        inner = '%s.%s' % (where, child.name) if where else child.name
        found.extend(self._findNamed(child, name, inner))
      elif self._getText(child) == name:
        found.append((child.lineno, where))
      else:
        found.extend(self._findNamed(child, name, where))
    return found
