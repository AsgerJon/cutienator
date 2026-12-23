"""
Qt's function 'qRegisterResourceData', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


class _Function(BaseObject, metaclass=MetaCute):
  """
  What stands behind 'qRegisterResourceData' and 'qUnregisterResourceData',
  the two functions the Python text of Qt's tool 'rcc' calls:

    rcc -g python resources.qrc -o resources_rc.py

  The tables of such a text are put behind the head of a resource file, as
  'rcc -binary' writes one, and handed to 'QResource.registerResource', which
  Qt has for that. So nothing of Qt is called that is not in its headers.
  """

  #  The tables registered now, each as the program handed them, with what
  #  was handed to Qt.
  __known_tables__ = []  # type: List[Tuple[Tuple[Any, ...], bytes]]

  @staticmethod
  def find(tables: Tuple[Any, ...]) -> int:
    """Gives the place of tables among those registered, or -1: Qt too tells
    them by where they are, and not by what is in them."""
    for place, (known, _) in enumerate(_Function.__known_tables__):
      if all(one is other for one, other in zip(known, tables)):
        return place
    return -1

  @staticmethod
  def join(version: int, tree: Any, name: Any, data: Any) -> bytes:
    """Gives the tables behind the head of a resource file: 'qres', the
    version, where each table begins and, from version 3 on, how the files
    may be compressed, which each file says itself too."""
    parts = [bytes(memoryview(each)) for each in (tree, data, name)]
    head = 24 if version > 2 else 20
    starts = [head, head + len(parts[0]), head + len(parts[0] + parts[1])]
    words = [version, *starts, *([0] if version > 2 else [])]
    return b'qres' + b''.join(
        word.to_bytes(4, 'big') for word in words) + b''.join(parts)

  @staticmethod
  @overload(int, object, object, object)
  def qRegisterResourceData(
      version: int, tree: object, name: object, data: object) -> bool:
    """
    Does what Qt's 'bool qRegisterResourceData(int version, const unsigned
    char *tree, const unsigned char *name, const unsigned char *data)' does:
    registers the resources of the Python text Qt's 'rcc' writes, so that
    'QIcon(":/open.png")' finds them. The text calls this as it is brought
    in, 'import resources_rc': write 'cutienator' for 'PySide6' in its first
    lines.

    Parameters
    ----------

    version : int
      The version of the tables, 1, 2 or 3.

    tree : object
      The table of the folders and files: any object with the buffer
      protocol, as bytes.

    name : object
      The table of their names.

    data : object
      The table of what is in them. The three are kept until
      'qUnregisterResourceData'.

    Returns
    -------

    bool
      True, also where the same tables are registered already. False for a
      version Qt does not know, and for tables that are not whole.
    """
    from . import QResource
    if version not in (1, 2, 3):
      return False
    tables = (version, tree, name, data)
    if _Function.find(tables) >= 0:
      return True
    joined = _Function.join(version, tree, name, data)
    if not QResource.registerResource(joined):
      return False
    _Function.__known_tables__.append((tables, joined))
    return True

  @staticmethod
  @overload(int, object, object, object)
  def qUnregisterResourceData(
      version: int, tree: object, name: object, data: object) -> bool:
    """
    Does what Qt's 'bool qUnregisterResourceData(int version, const unsigned
    char *tree, const unsigned char *name, const unsigned char *data)' does:
    ends what 'qRegisterResourceData' did with the very same tables.

    Parameters
    ----------

    version : int
      The version of the tables, 1, 2 or 3.

    tree : object
      The table of the folders and files, the object handed over before.

    name : object
      The table of their names.

    data : object
      The table of what is in them.

    Returns
    -------

    bool
      True, also where they were not registered, as Qt gives it, and False
      for a version it does not know. Where something still reads them, as a
      QFile that is open, it goes on, and the tables are kept.
    """
    from . import QResource
    if version not in (1, 2, 3):
      return False
    place = _Function.find((version, tree, name, data))
    if place >= 0:
      _, joined = _Function.__known_tables__.pop(place)
      QResource.unregisterResource(joined)
    return True


qRegisterResourceData = _Function.qRegisterResourceData
