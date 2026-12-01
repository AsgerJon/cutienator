"""FileSearch is Find in Files of CutiePy: a search through the files of
a folder, a few at a time."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING

from ._search_hit import SearchHit
from ._text_search import TextSearch

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional


class FileSearch:
  """
  Searches files for a 'TextSearch', a few at a time: 'step' searches
  until a time is up, so the window stays quick while a big folder is
  searched. Files that hold a zero byte in their first bytes are taken
  for binary and left out, as are files larger than 'LARGEST'. It stops
  at 'LIMIT' places, and says so. A file given a text, as an editor has
  it before it is saved, is searched in that text, not on the disk.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  LARGEST = 4 * 1024 * 1024
  LIMIT = 5000

  #  Fallback Variables

  #  Private Variables
  __search_files__ = None
  __search_spec__ = None
  __search_hits__ = None
  __search_next__ = 0
  __search_matched__ = None
  __search_texts__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSearch(self) -> TextSearch:
    """Gives what is looked for."""
    return self.__search_spec__

  def getHits(self) -> List[SearchHit]:
    """Gives the places found so far."""
    return list(self.__search_hits__)

  def getSearched(self) -> int:
    """Gives how many files are searched."""
    return self.__search_next__

  def getTotal(self) -> int:
    """Gives how many files there are to search."""
    return len(self.__search_files__)

  def getMatchedFiles(self) -> int:
    """Gives how many files have a place found."""
    return len(self.__search_matched__)

  def isDone(self) -> bool:
    """Tells whether every file is searched, or the limit reached."""
    if self.isCapped():
      return True
    return self.__search_next__ >= len(self.__search_files__)

  def isCapped(self) -> bool:
    """Tells whether the search stopped at the limit."""
    return len(self.__search_hits__) >= self.LIMIT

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

  def __init__(self, files: List[str], search: TextSearch,
               texts: Optional[Dict[str, str]] = None) -> None:
    """A search for a 'TextSearch' through files, by their paths, those
    given texts searched in them.

    Raises
    ------

    re.error
      The search is a regular expression Python refuses.
    """
    search.getPattern()
    self.__search_files__ = list(files)
    self.__search_spec__ = search
    self.__search_hits__ = []
    self.__search_matched__ = set()
    self.__search_texts__ = dict(texts or {})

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
    """Searches files until a time is up, or all are searched."""
    ends = time.perf_counter() + seconds
    files = self.__search_files__
    while not self.isDone() and time.perf_counter() < ends:
      path = files[self.__search_next__]
      self.__search_next__ += 1
      self._searchFile(path)

  def _searchFile(self, path: str) -> None:
    """Searches one file."""
    text = self.__search_texts__.get(path)
    if text is None:
      try:
        if os.path.getsize(path) > self.LARGEST:
          return
        with open(path, 'rb') as file:
          data = file.read()
      except OSError:
        return
      if b'\0' in data[:8192]:
        return
      text = data.decode('utf-8', 'replace')
    spans = self.__search_spec__.findAll(text, self.LIMIT)
    if not spans:
      return
    self.__search_matched__.add(path)
    line, lineStart, lineEnd = 1, 0, text.find('\n')
    for start, end in spans:
      while lineEnd >= 0 and start > lineEnd:
        line += 1
        lineStart, lineEnd = lineEnd + 1, text.find('\n', lineEnd + 1)
      stop = len(text) if lineEnd < 0 else lineEnd
      length = min(end, stop) - start
      self.__search_hits__.append(SearchHit(
          path, line, start - lineStart, max(1, length),
          text[lineStart:stop].rstrip('\r')))
      if self.isCapped():
        return
