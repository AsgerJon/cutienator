"""
Qt's macro 'QT_TRID_N_NOOP', which marks the name of a text with a number to
be translated later.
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
  def QT_TRID_N_NOOP(id: str) -> str:
    """
    Does what Qt's 'QT_TRID_N_NOOP(id)' does, a macro: gives the name back,
    which 'qtTrId' is asked for the text of later, with a number:

      FILES = QT_TRID_N_NOOP('menu-files')
      ... qtTrId(FILES, 3) ...

    'lupdate' knows this name in C++ alone, as 'QT_TRID_NOOP'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TRID_N_NOOP

    Parameters
    ----------

    id : str
      The name of the text, as 'qtTrId' takes it.

    Returns
    -------

    str
      The name, the very same.
    """
    #  #define QT_TRID_N_NOOP(id) id
    return id


QT_TRID_N_NOOP = _Function.QT_TRID_N_NOOP
