"""
ReadSpace has a name read in a class body leave nothing behind.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class ReadSpace:
  """
  What the namespaces of the cute classes have in common, written before
  the namespace of worktoy they are built on:

    class CuteSpace(ReadSpace, ABCSpace):

  You never make one.

  Why it exists
  -------------

  A class body reads many names it never bound, as 'overload' or 'int':
  its namespace raises 'KeyError', and Python looks among the global
  names. worktoy's 'AbstractNamespace' raises the one it caught, which a
  local name of its own holds: the exception and the frame it went
  through hold each other, until Python's collector runs.

  A cute class is made at its first use, often in the middle of a
  function of the program, and that frame holds the frames that led to
  it, with all their objects. So the first 'paintEvent' of a program
  kept its QPainter though it had returned, and Qt said at every repaint
  after it that the painter was still active.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __getitem__(self, key: str, **kwargs: Any) -> Any:
    """
    Gives what the class body bound to a name, as worktoy does.

    Raises
    ------

    KeyError
      The body never bound the name. A new one: that of worktoy is let
      go of, with the frames it holds.
    """
    try:
      return super().__getitem__(key, **kwargs)
    except KeyError as keyError:
      keyError.__traceback__ = None
    raise KeyError(key)
