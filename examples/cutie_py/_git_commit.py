"""GitCommit is one commit of the history of a repository, as its log
shows it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List


class GitCommit:
  """
  One commit of the log of a repository: its hash, whole and short, its
  author, its date as git writes it (ISO 8601), the first line of its
  message, and the names pointing at it, as branches and tags.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __commit_hash__ = None
  __commit_short__ = None
  __commit_author__ = None
  __commit_date__ = None
  __commit_subject__ = None
  __commit_names__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHash(self) -> str:
    """Gives the whole hash."""
    return self.__commit_hash__

  def getShort(self) -> str:
    """Gives the short hash git shows."""
    return self.__commit_short__

  def getAuthor(self) -> str:
    """Gives the name of the author."""
    return self.__commit_author__

  def getDate(self) -> str:
    """Gives the date of the author, ISO 8601."""
    return self.__commit_date__

  def getSubject(self) -> str:
    """Gives the first line of the message."""
    return self.__commit_subject__

  def getNames(self) -> List[str]:
    """Gives the branches and tags pointing at it, as 'HEAD -> main'."""
    return list(self.__commit_names__)

  def describe(self) -> str:
    """Gives the commit on one line, as the log shows it."""
    names = ' (%s)' % ', '.join(self.__commit_names__) if (
        self.__commit_names__) else ''
    return '%s  %s%s  - %s, %s' % (
        self.__commit_short__, self.__commit_subject__, names,
        self.__commit_author__, self.__commit_date__[:16].replace('T', ' '))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, hash_: str, short: str, author: str, date: str,
               subject: str, names: List[str]) -> None:
    """A commit as the log tells it."""
    self.__commit_hash__, self.__commit_short__ = hash_, short
    self.__commit_author__, self.__commit_date__ = author, date
    self.__commit_subject__, self.__commit_names__ = subject, list(names)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PYTHON API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Gives the commit by its short hash and subject."""
    return 'GitCommit(%r, %r)' % (self.__commit_short__,
                                  self.__commit_subject__)
