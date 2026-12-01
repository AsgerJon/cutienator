"""GitFileState is what git says of one changed file of a repository: its
path and how it differs in the index and in the folder."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class GitFileState:
  """
  One file that differs from git's last commit, as 'git status
  --porcelain' tells it: its path relative to the repository, the path
  it had before a rename, and two letters, how the index (what the next
  commit takes) and the folder differ: 'M' changed, 'A' added, 'D'
  deleted, 'R' renamed, 'U' in conflict, '?' not tracked, ' ' alike.
  'getKind' names the change in a word for the user and for the colors
  of the tree of files.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The pairs of letters git writes for a conflict.
  CONFLICTS = ('DD', 'AU', 'UD', 'UA', 'DU', 'AA', 'UU')

  #  Fallback Variables

  #  Private Variables
  __state_path__ = None
  __state_before__ = None
  __state_index__ = ' '
  __state_folder__ = ' '

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """Gives the path relative to the repository, with '/'."""
    return self.__state_path__

  def getBefore(self) -> Optional[str]:
    """Gives the path before a rename, or None."""
    return self.__state_before__

  def getLetters(self) -> str:
    """Gives the two letters of git: the index, then the folder."""
    return self.__state_index__ + self.__state_folder__

  def isUntracked(self) -> bool:
    """Tells whether git does not track the file yet."""
    return self.getLetters() == '??'

  def isConflict(self) -> bool:
    """Tells whether a merge left the file in conflict."""
    return self.getLetters() in self.CONFLICTS

  def isStaged(self) -> bool:
    """Tells whether the index holds a change of the file."""
    return self.__state_index__ not in ' ?' and not self.isConflict()

  def isDeleted(self) -> bool:
    """Tells whether the file is gone, from the folder or the index."""
    return 'D' in self.getLetters() and not self.isConflict()

  def getKind(self) -> str:
    """Gives the change in a word: 'conflict', 'untracked', 'added',
    'deleted', 'renamed' or 'modified'."""
    if self.isConflict():
      return 'conflict'
    if self.isUntracked():
      return 'untracked'
    letters = self.getLetters()
    if 'A' in letters:
      return 'added'
    if 'D' in letters:
      return 'deleted'
    if 'R' in letters or 'C' in letters:
      return 'renamed'
    return 'modified'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, letters: str, path: str,
               before: Optional[str] = None) -> None:
    """A file of two letters of git, a path, and the path before a
    rename."""
    if len(letters) != 2:
      raise ValueError("git writes two letters of a file, not '%s'."
                       % letters)
    self.__state_index__, self.__state_folder__ = letters[0], letters[1]
    self.__state_path__, self.__state_before__ = path, before

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PYTHON API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Gives the state as code that makes it."""
    return 'GitFileState(%r, %r)' % (self.getLetters(), self.__state_path__)
