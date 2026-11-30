"""AiMemory keeps the suggestions of the language model the user kept."""
from __future__ import annotations

import json
import os
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional

  Entry = Dict[str, Any]


class AiMemory:
  """
  Remembers what became of each suggestion of the language model the
  user took with Tab: 'kept', when it was still there, as it was or
  changed a little, a while after; 'erased', when it was undone or
  deleted by then. One line of JSON for each, in a file of its own, by
  default 'ai_memory.jsonl' beside the session file, with the time, the
  file, the model, the text before the suggestion and after it, what
  the model offered and what of it stood when it was judged.

  The suggestions kept teach the model what the user likes: 'getKept'
  gives them, the oldest first, for 'HistoryLibrary' to show the model
  with each question; see 'AiCompletion.writePrompt'. The file is also
  a set of examples to fine-tune a model with, the erased ones telling
  what the user does not want. 'forget' deletes it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How much of the text before and after a suggestion is kept with it.
  BEFORE = 1500
  AFTER = 500

  #  Fallback Variables

  #  Private Variables
  __memory_path__ = None
  __memory_entries__ = None
  __memory_stamp__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """
    Gives the file the suggestions are remembered in.

    Raises
    ------

    MissingVariable
      'setPath' has not been called.
    """
    if self.__memory_path__ is None:
      raise MissingVariable(self, '__memory_path__', str)
    return self.__memory_path__

  def getEntries(self) -> List[Entry]:
    """Gives every suggestion remembered, the oldest first, read again
    when the file changed. A line that is no entry raises: the file is
    Cute IDE's own."""
    path = self.getPath()
    if not os.path.isfile(path):
      return []
    stamp = os.stat(path).st_mtime_ns, os.path.getsize(path)
    if stamp != self.__memory_stamp__:
      entries = []
      with open(path, encoding='utf-8') as file:
        for number, line in enumerate(file, 1):
          if not line.strip():
            continue
          try:
            entry = json.loads(line)
          except ValueError as refusal:
            raise ValueError('line %d of %s is no JSON: %s' % (
                number, path, refusal))
          if not isinstance(entry, dict) or entry.get('outcome') not in (
              'kept', 'erased'):
            raise ValueError('line %d of %s is no suggestion remembered' % (
                number, path))
          entries.append(entry)
      self.__memory_entries__ = entries
      self.__memory_stamp__ = stamp
    return list(self.__memory_entries__)

  def countKept(self) -> int:
    """Tells how many suggestions the user kept."""
    return sum(1 for e in self.getEntries() if e['outcome'] == 'kept')

  def getKept(self) -> List[Entry]:
    """Gives the suggestions the user kept, the oldest first."""
    return [e for e in self.getEntries() if e['outcome'] == 'kept']

  def countErased(self) -> int:
    """Tells how many suggestions the user erased."""
    return sum(1 for e in self.getEntries() if e['outcome'] == 'erased')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPath(self, path: str) -> None:
    """Sets the file the suggestions are remembered in."""
    self.__memory_path__ = os.path.abspath(path)
    self.__memory_stamp__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def record(self, outcome: str, path: Optional[str], model: Optional[str],
             before: str, offered: str, kept: str, after: str) -> Entry:
    """
    Remembers what became of a suggestion taken, and gives the entry.

    Raises
    ------

    ValueError
      'outcome' is neither 'kept' nor 'erased'.
    OSError
      The file cannot be written.
    """
    if outcome not in ('kept', 'erased'):
      raise ValueError("a suggestion is 'kept' or 'erased', not %r" % (
          outcome,))
    entry = {
        'time': time.strftime('%Y-%m-%dT%H:%M:%S'),
        'outcome': outcome,
        'file': path or '',
        'model': model or '',
        'before': before[-self.BEFORE:],
        'offered': offered,
        'kept': kept,
        'after': after[:self.AFTER],
    }
    target = self.getPath()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, 'a', encoding='utf-8') as file:
      file.write(json.dumps(entry, ensure_ascii=False) + '\n')
    return entry

  def forget(self) -> None:
    """Deletes every suggestion remembered, the file with them."""
    path = self.getPath()
    if os.path.isfile(path):
      os.remove(path)
    self.__memory_entries__ = []
    self.__memory_stamp__ = None
