"""ProjectIndex is what Cute IDE knows of the folder open: its files, and
the classes and functions of its files of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  Symbol = Tuple[str, str, str, int]


class ProjectIndex:
  """
  The files of the folder open, and the classes and functions defined
  in its files of Python, gathered a little at a time: 'step' works
  until a time is up, so a large folder never stops the window. It
  first walks the folders, leaving out those in 'SKIPPED' and those
  whose names begin with a dot, then reads each file of Python for the
  lines that begin with 'def' or 'class'. It stops at 'LIMIT' files,
  and says so.

  A symbol is a name, its kind ('class', 'function' or 'method': a
  function written inside something), the path of its file and its
  line.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SKIPPED = frozenset((
      '__pycache__', 'node_modules', 'venv', 'env', 'build', 'dist',
      'site-packages'))
  LIMIT = 100000
  #  Files of Python larger than this are not read for symbols.
  LARGEST = 1024 * 1024

  #  Fallback Variables

  #  Private Variables
  __index_root__ = None
  __index_folders__ = None
  __index_files__ = None
  __index_next__ = 0
  __index_symbols__ = None
  __index_by_file__ = None
  __symbol_pattern__ = re.compile(
      r'^([ \t]*)(?:async[ \t]+)?(def|class)[ \t]+(\w+)', re.MULTILINE)

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRoot(self) -> str:
    """Gives the folder."""
    return self.__index_root__

  def getFiles(self) -> List[str]:
    """Gives the paths of the files found so far."""
    return list(self.__index_files__)

  def getSymbols(self) -> List[Symbol]:
    """Gives the symbols found so far."""
    symbols = []
    for found in self.__index_by_file__.values():
      symbols.extend(found)
    return symbols

  def isWalked(self) -> bool:
    """Tells whether every folder is walked."""
    return not self.__index_folders__

  def isDone(self) -> bool:
    """Tells whether every folder is walked and every file of Python
    read."""
    if not self.isWalked():
      return False
    return self.__index_next__ >= len(self.__index_files__)

  def isCapped(self) -> bool:
    """Tells whether the walk stopped at the limit of files."""
    return len(self.__index_files__) >= self.LIMIT

  def describe(self) -> str:
    """Says how far the index is, for the status bar, or nothing when it
    is done."""
    if not self.isWalked():
      return 'Indexing: %d files found' % len(self.__index_files__)
    if not self.isDone():
      return 'Indexing: %d of %d files read' % (
          self.__index_next__, len(self.__index_files__))
    if self.isCapped():
      return 'Only the first %d files are indexed' % self.LIMIT
    return ''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, root: str) -> None:
    """An index of a folder, empty until 'step' is called."""
    self.__index_root__ = os.path.abspath(root)
    self.__index_folders__ = [self.__index_root__]
    self.__index_files__ = []
    self.__index_by_file__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def step(self, seconds: float) -> None:
    """Walks folders and reads files until a time is up."""
    ends = time.perf_counter() + seconds
    while not self.isDone() and time.perf_counter() < ends:
      if self.__index_folders__:
        self._walkFolder(self.__index_folders__.pop())
        continue
      path = self.__index_files__[self.__index_next__]
      self.__index_next__ += 1
      if path.endswith('.py'):
        self.noteFile(path)

  def _walkFolder(self, folder: str) -> None:
    """Notes the files of a folder, and its folders to walk."""
    if self.isCapped():
      self.__index_folders__ = []
      return
    try:
      entries = sorted(os.scandir(folder), key=lambda e: e.name)
    except OSError:
      return
    for entry in entries:
      try:
        isFolder = entry.is_dir(follow_symlinks=False)
      except OSError:
        continue
      if isFolder:
        if entry.name not in self.SKIPPED and entry.name[:1] != '.':
          self.__index_folders__.append(entry.path)
      elif len(self.__index_files__) < self.LIMIT:
        self.__index_files__.append(entry.path)

  def noteFile(self, path: str) -> None:
    """Reads the symbols of a file of Python again, as after it is
    saved."""
    try:
      if os.path.getsize(path) > self.LARGEST:
        return
      with open(path, encoding='utf-8', errors='replace') as file:
        text = file.read()
    except OSError:
      self.__index_by_file__.pop(path, None)
      return
    symbols, line, last = [], 1, 0
    for match in self.__symbol_pattern__.finditer(text):
      line += text.count('\n', last, match.start())
      last = match.start()
      kind = 'class' if match.group(2) == 'class' else (
          'method' if match.group(1) else 'function')
      symbols.append((match.group(3), kind, path, line))
    self.__index_by_file__[path] = symbols

  def noteCreated(self, path: str) -> None:
    """Notes a file made, as by the project panel."""
    if path not in self.__index_files__:
      self.__index_files__.append(path)
    if path.endswith('.py'):
      self.noteFile(path)

  def noteRemoved(self, path: str) -> None:
    """Forgets a file, or every file of a folder, removed."""
    inside = path.rstrip(os.sep) + os.sep
    kept = [p for p in self.__index_files__
            if p != path and not p.startswith(inside)]
    self.__index_next__ -= len(self.__index_files__) - len(kept)
    self.__index_next__ = max(0, min(self.__index_next__, len(kept)))
    self.__index_files__ = kept
    for known in list(self.__index_by_file__):
      if known == path or known.startswith(inside):
        del self.__index_by_file__[known]

  def findSymbols(self, name: str) -> List[Symbol]:
    """Gives the symbols of a name, the classes first."""
    found = [s for s in self.getSymbols() if s[0] == name]
    order = {'class': 0, 'function': 1, 'method': 2}
    return sorted(found, key=lambda s: (order[s[1]], s[2], s[3]))

  def getRelative(self, path: str) -> str:
    """Gives a path from the folder."""
    return os.path.relpath(path, self.__index_root__)
