"""LocalHistory keeps the versions of the files Cute IDE saves."""
from __future__ import annotations

import hashlib
import os
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple


class LocalHistory:
  """
  Keeps each version of a file that Cute IDE saves, as the local history
  of PyCharm does, in a folder of its own, by default 'history' beside
  the session file. Each file has a folder there, named by a hash of
  its path, with 'path.txt' holding the path and one file for each
  version, named by the time it was kept, in nanoseconds since 1970,
  and why it was kept, as '1795600000000000000-save.txt'.

  Why a version is kept, as 'record' is told:

  - 'disk': the file as it was on the disk before Cute IDE first wrote
    it, so that what a save replaced can be had again.
  - 'save': a save the user asked for.
  - 'auto-save': a save Cute IDE made by itself.
  - 'revert': the text of the editor before a version was put back.

  A version whose text is that of the newest kept is not kept again. At
  most '__kept_versions__' are kept for each file; the oldest go first.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def describe(why: str) -> str:
    """Gives in words why a version was kept, as 'Saved' for 'save'."""
    return {
        'disk': 'Before Cute IDE wrote it',
        'save': 'Saved',
        'auto-save': 'Saved by itself',
        'revert': 'Before a version was put back',
    }[why]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  __kept_versions__ = 100
  __reasons__ = ('disk', 'save', 'auto-save', 'revert')

  #  Fallback Variables

  #  Private Variables
  __history_folder__ = None
  __last_stamp__ = 0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFolder(self) -> str:
    """
    Gives the folder the versions are kept in.

    Raises
    ------

    MissingVariable
      'setFolder' has not been called.
    """
    if self.__history_folder__ is None:
      raise MissingVariable(self, '__history_folder__', str)
    return self.__history_folder__

  def getFileFolder(self, path: str) -> str:
    """Gives the folder the versions of one file are kept in, whether it
    exists or not: named by a hash of the full path of the file."""
    name = hashlib.sha1(os.path.abspath(path).encode('utf-8')).hexdigest()
    return os.path.join(self.getFolder(), name[:20])

  def getVersions(self, path: str) -> List[Tuple[int, str]]:
    """Gives the versions kept of a file, the newest first, each as the
    time it was kept, in nanoseconds since 1970, and why; see the class.
    Empty for a file with none."""
    folder = self.getFileFolder(path)
    if not os.path.isdir(folder):
      return []
    found = []
    for name in os.listdir(folder):
      if name == 'path.txt' or not name.endswith('.txt'):
        continue
      stamp, _, why = name[:-len('.txt')].partition('-')
      if stamp.isdigit() and why in self.__reasons__:
        found.append((int(stamp), why))
    return sorted(found, reverse=True)

  def readVersion(self, path: str, stamp: int) -> str:
    """
    Gives the text of one version of a file, by the time it was kept.

    Raises
    ------

    KeyError
      The file has no version kept at that time.
    """
    for kept, why in self.getVersions(path):
      if kept == stamp:
        name = '%d-%s.txt' % (kept, why)
        with open(os.path.join(self.getFileFolder(path), name),
                  encoding='utf-8') as file:
          return file.read()
    raise KeyError('%s has no version kept at %d' % (path, stamp))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFolder(self, folder: str) -> None:
    """Sets the folder the versions are kept in; it is made when the first
    version is kept."""
    self.__history_folder__ = os.path.abspath(folder)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def record(self, path: str, text: str, why: str) -> bool:
    """
    Keeps a version of a file; tells whether it was kept, which it is
    not when its text is that of the newest version kept already.

    Raises
    ------

    ValueError
      'why' is none of the reasons the class names.
    OSError
      The version cannot be written.
    """
    if why not in self.__reasons__:
      raise ValueError('%r is no reason to keep a version, as %s' % (
          why, ', '.join(self.__reasons__)))
    versions = self.getVersions(path)
    if versions and self.readVersion(path, versions[0][0]) == text:
      return False
    folder = self.getFileFolder(path)
    os.makedirs(folder, exist_ok=True)
    named = os.path.join(folder, 'path.txt')
    if not os.path.isfile(named):
      with open(named, 'w', encoding='utf-8') as file:
        file.write(os.path.abspath(path))
    #  Two versions kept within the same nanosecond, as by a check, still
    #  have their order.
    stamp = max(time.time_ns(), self.__last_stamp__ + 1)
    self.__last_stamp__ = stamp
    with open(os.path.join(folder, '%d-%s.txt' % (stamp, why)), 'w',
              encoding='utf-8') as file:
      file.write(text)
    for old, oldWhy in self.getVersions(path)[self.__kept_versions__:]:
      os.remove(os.path.join(folder, '%d-%s.txt' % (old, oldWhy)))
    return True

  def hasVersions(self, path: str) -> bool:
    """Tells whether any version of the file is kept."""
    return bool(self.getVersions(path))
