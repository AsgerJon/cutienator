"""HistoryLibrary gives the suggestions the user kept as the files the
language model is shown before each question."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Sequence, Tuple

  Entry = Dict[str, Any]


class HistoryLibrary:
  """
  The library of the suggestions the user kept, put before every
  question to the model as files of a repository, so it sees how the
  user writes code; as comp1337 has it (github.com/AsgerJon/comp1337).
  No training: the history is part of the prompt, and the server keeps
  what it read of it in its cache, as it reuses any start of a prompt
  that did not change:

  - It runs from the oldest to the newest, so a suggestion kept is put
    at its end, and only that one file is read anew.
  - When it outgrows its budget of letters, it starts again from the
    newest that fill 'REFILL' percent of the budget, so it is read
    whole again seldom, not at each suggestion kept.

  Each file is the end of the code before the suggestion, 'BEFORE'
  letters, what of it the user kept, and the start of the code after
  it, 'AFTER' letters, named 'kept_1.py', 'kept_2.py' and so on, with
  the ending of the file it was kept in.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def showEntry(cls, entry: Entry) -> str:
    """Gives a suggestion kept as the model is shown it: the code before,
    what was kept, the code after."""
    return '%s%s%s' % (entry['before'][-cls.BEFORE:], entry['kept'],
                       entry['after'][:cls.AFTER])

  @staticmethod
  def findEnding(path: str) -> str:
    """Gives the ending of the name of a file with its dot, '' for
    none."""
    return os.path.splitext(path or '')[1]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Letters of the code before and after a suggestion the model is shown.
  BEFORE = 300
  AFTER = 100
  #  How full the library is when it starts again, in percent of its
  #  budget.
  REFILL = 75

  #  Fallback Variables

  #  Private Variables
  #  The place in the suggestions kept the library starts at.
  __library_start__ = 0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getStart(self) -> int:
    """Gives the place in the suggestions kept the library starts at."""
    return self.__library_start__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findFiles(self, kept: Sequence[Entry], budget: int
                ) -> List[Tuple[str, str]]:
    """Gives the library of the suggestions kept, the oldest first,
    within a budget of letters: the name and the text of each file."""
    start = self.__library_start__
    if start > len(kept):
      start = 0
    sizes = [len(self.showEntry(entry)) for entry in kept]
    if sum(sizes[start:]) > budget:
      floor = budget * self.REFILL // 100
      start, used = len(kept), 0
      while start and used + sizes[start - 1] <= floor:
        start -= 1
        used += sizes[start]
    self.__library_start__ = start
    return [('kept_%d%s' % (index - start + 1,
                            self.findEnding(kept[index]['file'])),
             self.showEntry(kept[index]))
            for index in range(start, len(kept))]

  def reset(self) -> None:
    """Starts the library again from the oldest suggestion kept, as when
    the history is deleted."""
    self.__library_start__ = 0
