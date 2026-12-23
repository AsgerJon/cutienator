"""
Qt's macro 'QT_TRANSLATE_NOOP', which marks a text to be translated later.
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
  @overload(str, str)
  def QT_TRANSLATE_NOOP(scope: str, x: str) -> str:
    """
    Does what Qt's 'QT_TRANSLATE_NOOP(scope, x)' does, a macro: gives the
    text back, and has 'lupdate' find it for the translators. It is
    translated later, in the same context:

      NAMES = [QT_TRANSLATE_NOOP('Menu', 'Open')]
      ... QCoreApplication.translate('Menu', NAMES[0]) ...

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TRANSLATE_NOOP

    Parameters
    ----------

    scope : str
      The context 'QCoreApplication.translate' is asked for the text in.

    x : str
      The text, as it stands in the program.

    Returns
    -------

    str
      The text, the very same.
    """
    #  #define QT_TRANSLATE_NOOP(scope, x) x
    return x


QT_TRANSLATE_NOOP = _Function.QT_TRANSLATE_NOOP
