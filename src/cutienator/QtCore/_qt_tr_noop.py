"""
Qt's macro 'QT_TR_NOOP', which marks a text to be translated later.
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
  def QT_TR_NOOP(x: str) -> str:
    """
    Does what Qt's 'QT_TR_NOOP(x)' does, a macro: gives the text back, and
    has 'lupdate' find it for the translators. In a program of Python
    'lupdate' writes it down in no context, whatever class it stands in, so
    it is translated later in the empty one:

      NAMES = [QT_TR_NOOP('Open'), QT_TR_NOOP('Close')]
      ... QCoreApplication.translate('', NAMES[0]) ...

    'QT_TRANSLATE_NOOP' names the context itself.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TR_NOOP

    Parameters
    ----------

    x : str
      The text, as it stands in the program.

    Returns
    -------

    str
      The text, the very same.
    """
    #  #define QT_TR_NOOP(x) x
    return x


QT_TR_NOOP = _Function.QT_TR_NOOP
