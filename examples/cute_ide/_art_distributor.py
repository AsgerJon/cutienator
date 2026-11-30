"""ArtDistributor grants each docstring and body a picture of its own
from the pool of a scheme in a folder, and remembers it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import random
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional, Sequence

  Granted = Dict[str, Dict[str, Dict[str, str]]]


class ArtDistributor:
  """
  Grants what a window belongs to, as 'module.Class.method', a picture
  of the pool of a scheme in a folder, at random, among those granted
  fewest times in that pool so far, and keeps it: the same docstring
  shows the same picture tomorrow. A grant whose picture left the pool
  is made anew.

  The grants are kept in a file of their own, by default 'art.json'
  beside the session file: by scheme, then pool, then what the picture
  belongs to, the picture's name in the scheme's folder. The file is
  written at each new grant; a file that is not Cute IDE's raises.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __art_path__ = None
  __art_granted__ = None
  __art_random__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """
    Gives the file the grants are kept in.

    Raises
    ------

    MissingVariable
      'setPath' has not been called.
    """
    if self.__art_path__ is None:
      raise MissingVariable(self, '__art_path__', str)
    return self.__art_path__

  def getGranted(self) -> Granted:
    """
    Gives every grant, read from the file at first use.

    Raises
    ------

    ValueError
      The file holds what is no grants of pictures.
    """
    if self.__art_granted__ is None:
      path = self.getPath()
      granted = {}
      if os.path.isfile(path):
        with open(path, encoding='utf-8') as file:
          try:
            granted = json.load(file)
          except ValueError as refusal:
            raise ValueError('%s is no JSON: %s' % (path, refusal))
        if not isinstance(granted, dict) or not all(
            isinstance(pools, dict) and all(
                isinstance(owners, dict) and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in owners.items())
                for owners in pools.values())
            for pools in granted.values()):
          raise ValueError('%s holds no grants of pictures.' % path)
      self.__art_granted__ = granted
    return self.__art_granted__

  def _getRandom(self) -> random.Random:
    """Gives the random numbers grants are drawn by."""
    if self.__art_random__ is None:
      self.__art_random__ = random.Random()
    return self.__art_random__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPath(self, path: str) -> None:
    """Sets the file the grants are kept in; they are read again."""
    self.__art_path__ = os.path.abspath(path)
    self.__art_granted__ = None

  def setRandom(self, chance: random.Random) -> None:
    """Sets the random numbers grants are drawn by, as for a check."""
    self.__art_random__ = chance

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def grant(self, pack: str, pool: str, owner: str,
            pictures: Sequence[str]) -> str:
    """
    Gives the picture granted to what a window belongs to, of the
    pictures of a scheme's pool, by their names in its folder, granting
    one where none is yet.

    Raises
    ------

    ValueError
      The pool has no pictures.
    OSError
      A new grant cannot be written.
    """
    if not pictures:
      raise ValueError("The pool '%s' of '%s' has no pictures." % (
          pool, pack))
    owners = self.getGranted().setdefault(pack, {}).setdefault(pool, {})
    held = owners.get(owner)
    if held in pictures:
      return held
    counts = {picture: 0 for picture in pictures}
    for granted in owners.values():
      if granted in counts:
        counts[granted] += 1
    fewest = min(counts.values())
    picture = self._getRandom().choice(
        [p for p in pictures if counts[p] == fewest])
    owners[owner] = picture
    self._write()
    return picture

  def forget(self, pack: Optional[str] = None) -> None:
    """Forgets the grants of a pack, or of every pack, so they are made
    anew."""
    granted = self.getGranted()
    if pack is None:
      granted.clear()
    else:
      granted.pop(pack, None)
    self._write()

  def _write(self) -> None:
    """Writes the grants to their file."""
    path = self.getPath()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as file:
      json.dump(self.getGranted(), file, indent=1, sort_keys=True)
