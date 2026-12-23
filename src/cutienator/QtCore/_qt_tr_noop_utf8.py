"""
Qt's macro 'QT_TR_NOOP_UTF8', which marks a text to be translated later.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file, which takes the arguments
  it names."""

  @staticmethod
  @overload(str)
  def QT_TR_NOOP_UTF8(x: str) -> str:
    """
    Does what Qt's 'QT_TR_NOOP_UTF8(x)' does, a macro: gives the text back.
    'lupdate' knows this name in C++ alone and passes it over in a program of
    Python: 'QT_TR_NOOP' is the one it finds there, and reads as UTF-8.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TR_NOOP_UTF8

    Parameters
    ----------

    x : str
      The text, as it stands in the program.

    Returns
    -------

    str
      The text, the very same.
    """
    #  #define QT_TR_NOOP_UTF8(x) x
    return x


QT_TR_NOOP_UTF8 = _Function.QT_TR_NOOP_UTF8
