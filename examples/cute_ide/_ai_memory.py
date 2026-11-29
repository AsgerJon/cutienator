"""AiMemory keeps the suggestions of the language model the user kept."""
from __future__ import annotations

import json
import os
import re
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional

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

  The suggestions kept teach the model what the user likes: 'findKept'
  gives those most like the code at the cursor, by the words they share
  with the text before it, the newest first among equals, to be shown to
  the model with each question; see 'AiCompletion.writePrompt'. The file
  is also a set of examples to fine-tune a model with, the erased ones
  telling what the user does not want.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findWords(text: str) -> FrozenSet[str]:
    """Gives the words of a text: names, numbers and keywords alike."""
    return frozenset(re.findall(r'[A-Za-z_]\w*', text))

  @staticmethod
  def showExample(entry: Entry) -> str:
    """Gives a suggestion kept as the model is shown it: the end of the
    text before it, what stood of it, and the start of the text after
    it."""
    before = entry['before'][-800:]
    after = entry['after'][:300]
    return '%s%s%s' % (before, entry['kept'], after)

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

  def findKept(self, before: str, count: int, budget: int) -> List[Entry]:
    """Gives at most 'count' suggestions kept, most like the code before
    the cursor first, all together shown in at most 'budget' letters;
    none that shares no word with it."""
    if count <= 0:
      return []
    here = self.findWords(before[-600:])
    scored = []
    for index, entry in enumerate(self.getEntries()):
      if entry['outcome'] != 'kept' or not entry['kept'].strip():
        continue
      words = self.findWords(entry['before'][-600:] + entry['kept'])
      shared = len(here & words)
      if shared:
        scored.append((shared / (len(here | words) or 1), index, entry))
    scored.sort(key=lambda found: (found[0], found[1]), reverse=True)
    chosen, used = [], 0
    for _, _, entry in scored:
      size = len(self.showExample(entry))
      if len(chosen) == count or used + size > budget:
        continue
      chosen.append(entry)
      used += size
    return chosen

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
