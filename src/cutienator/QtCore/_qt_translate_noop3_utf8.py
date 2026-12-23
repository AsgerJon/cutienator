"""
Qt's macro 'QT_TRANSLATE_NOOP3_UTF8', which marks a text to be translated
later.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file, which takes the arguments
  it names."""

  @staticmethod
  @overload(str, str, str)
  def QT_TRANSLATE_NOOP3_UTF8(
      scope: str,
      x: str,
      comment: str,
  ) -> Tuple[str, str]:
    """
    Does what Qt's 'QT_TRANSLATE_NOOP3_UTF8(scope, x, comment)' does, a
    macro: gives the text with its comment, as 'QT_TRANSLATE_NOOP3' does.
    'lupdate' knows this name in C++ alone and passes it over in a program of
    Python: there it finds 'QT_TRANSLATE_NOOP', and reads as UTF-8.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#QT_TRANSLATE_NOOP3_UTF8

    Parameters
    ----------

    scope : str
      The context 'QCoreApplication.translate' is asked for the text in.

    x : str
      The text, as it stands in the program.

    comment : str
      What tells this text from the same one with another meaning.

    Returns
    -------

    Tuple[str, str]
      The text and the comment, the very same.
    """
    #  #define QT_TRANSLATE_NOOP3_UTF8(scope, x, comment) {x, comment}
    return x, comment


QT_TRANSLATE_NOOP3_UTF8 = _Function.QT_TRANSLATE_NOOP3_UTF8
