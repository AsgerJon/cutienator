"""
Qt's macro 'QT_TR_N_NOOP', which marks a text with a number, '%n', to be
translated later.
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
  def QT_TR_N_NOOP(x: str) -> str:
    """
    Does what Qt's 'QT_TR_N_NOOP(x)' does, a macro: gives the text back. It
    is translated later, with the number:

      FILES = QT_TR_N_NOOP('%n file(s)')
      ... QCoreApplication.translate('Menu', FILES, None, 3) ...

    'lupdate' knows this name in C++ alone and passes it over in a program of
    Python: there it finds 'translate' and 'self.tr' where they are called
    with the text written out, and with a number after it.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TR_N_NOOP

    Parameters
    ----------

    x : str
      The text, as it stands in the program, with '%n' where the number goes.

    Returns
    -------

    str
      The text, the very same.
    """
    #  #define QT_TR_N_NOOP(x) x
    return x


QT_TR_N_NOOP = _Function.QT_TR_N_NOOP
