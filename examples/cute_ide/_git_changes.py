"""GitChanges is what changed in a file since the last commit of git,
for the gutter of Cute IDE."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import difflib
import os
import subprocess
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Hunk = Tuple[str, int, int, int, int]


class GitChanges:
  """
  The lines of a file as they are now, held against the file as git's
  last commit, 'HEAD', has it: each change is a hunk, as 'difflib' gives
  it, its kind, 'insert', 'replace' or 'delete', the lines of the commit
  from and to, and the lines now from and to, all counted from 0 and the
  ends left out.

  The class asks git itself, with 'git' run in the folder of the file:
  where the repository is, the text of the file at 'HEAD', and the name
  of the branch. What it asks is kept, the text of a file until the
  index or 'HEAD' of the repository changes. A file outside a
  repository, or not in its last commit, has no changes; nor does any
  file where git is not installed.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def runGit(folder: str, *arguments: str) -> Optional[str]:
    """Runs git in a folder, and gives what it wrote, or None when it
    failed or is not there."""
    try:
      done = subprocess.run(['git'] + list(arguments), cwd=folder,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            timeout=5)
    except (OSError, subprocess.SubprocessError):
      return None
    if done.returncode:
      return None
    return done.stdout.decode('utf-8', 'replace')

  @classmethod
  def findRepository(cls, path: str) -> Optional[Tuple[str, str]]:
    """Gives the folder of the repository a file is in, and the folder
    of git's own files, or None."""
    folder = os.path.dirname(os.path.abspath(path))
    known = cls.__known_repositories__
    if folder not in known:
      found = cls.runGit(folder, 'rev-parse', '--show-toplevel',
                         '--absolute-git-dir')
      parts = found.split('\n') if found else []
      known[folder] = (parts[0], parts[1]) if len(parts) > 1 else None
    return known[folder]

  @classmethod
  def readStamp(cls, gitFolder: str) -> Tuple[int, ...]:
    """Gives the times git's index and 'HEAD' changed, which tell when a
    commit was made or the branch changed."""
    stamps = []
    for name in ('index', 'HEAD'):
      try:
        stamps.append(os.stat(os.path.join(gitFolder, name)).st_mtime_ns)
      except OSError:
        stamps.append(0)
    return tuple(stamps)

  @classmethod
  def readCommitted(cls, path: str) -> Optional[List[str]]:
    """Gives the lines of a file as git's last commit has them, or None
    when it has not got the file."""
    repository = cls.findRepository(path)
    if repository is None:
      return None
    root, gitFolder = repository
    stamp = cls.readStamp(gitFolder)
    held = cls.__known_texts__.get(path)
    if held is not None and held[0] == stamp:
      return held[1]
    relative = os.path.relpath(os.path.abspath(path), root)
    text = cls.runGit(root, 'show', 'HEAD:%s' % relative.replace(
        os.sep, '/'))
    lines = None if text is None else text.replace('\r\n', '\n').split('\n')
    cls.__known_texts__[path] = (stamp, lines)
    return lines

  @classmethod
  def readBranch(cls, path: str) -> Optional[str]:
    """Gives the name of the branch of the repository a file or folder
    is in, or None."""
    folder = path if os.path.isdir(path) else os.path.dirname(path)
    name = cls.runGit(folder, 'rev-parse', '--abbrev-ref', 'HEAD')
    return None if name is None else name.strip()

  @classmethod
  def forget(cls) -> None:
    """Forgets what git told, as when the folder open changes."""
    cls.__known_repositories__ = {}
    cls.__known_texts__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __known_repositories__ = {}
  __known_texts__ = {}
  __committed_lines__ = None
  __changes_hunks__ = None
  __changes_count__ = 0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHunks(self) -> List[Hunk]:
    """Gives the changes, in order."""
    return list(self.__changes_hunks__)

  def getMarks(self) -> Dict[int, str]:
    """Gives the mark of each line now, from 0: 'added' or 'changed';
    and 'deleted' on the line lines were taken out before, or on the
    last line when they were taken out at the end."""
    marks = {}
    for kind, first, end, start, stop in self.__changes_hunks__:
      if kind == 'delete':
        marks.setdefault(self._findDeletedLine(start), 'deleted')
        continue
      for line in range(start, stop):
        marks[line] = 'added' if kind == 'insert' else 'changed'
    return marks

  def _findDeletedLine(self, start: int) -> int:
    """Gives the line a deletion is marked on: the line after it, or
    the last line when it was at the end."""
    return max(0, min(start, self.__changes_count__ - 1))

  def findHunk(self, line: int) -> Optional[Hunk]:
    """Gives the change at a line now, from 0, or None."""
    for hunk in self.__changes_hunks__:
      kind, first, end, start, stop = hunk
      if start <= line < stop or (kind == 'delete' and (
          line == self._findDeletedLine(start))):
        return hunk
    return None

  def getCommittedLines(self, hunk: Hunk) -> List[str]:
    """Gives the lines of a change as the commit has them."""
    return self.__committed_lines__[hunk[1]:hunk[2]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives how many changes there are."""
    return len(self.__changes_hunks__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, committed: List[str], lines: List[str]) -> None:
    """The changes from the lines committed to the lines now."""
    self.__committed_lines__ = list(committed)
    self.__changes_count__ = len(lines)
    matcher = difflib.SequenceMatcher(None, self.__committed_lines__,
                                      list(lines), autojunk=False)
    self.__changes_hunks__ = [
        (kind, first, end, start, stop)
        for kind, first, end, start, stop in matcher.get_opcodes()
        if kind != 'equal']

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

  def createRevert(self, hunk: Hunk, lines: List[str]
                   ) -> Tuple[int, int, Optional[List[str]]]:
    """Gives the edit of whole lines that puts a change back as the
    commit has it, for 'CodeEditor.applyLineEdits': the first and last
    line, from 1, and the lines in their place, or None where they go;
    the lines are those now. Lines taken out come back before the line
    after them, or after the last line."""
    kind, first, end, start, stop = hunk
    committed = self.getCommittedLines(hunk)
    if kind == 'insert':
      return start + 1, stop, None
    if kind == 'replace':
      return start + 1, stop, committed
    if start < len(lines):
      return start + 1, start + 1, committed + [lines[start]]
    return len(lines), len(lines), [lines[-1]] + committed
