"""
Qt's function 'Qt::mightBeRichText', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  def mightBeRichText(text: str) -> bool:
    """
    Calls Qt's 'bool Qt::mightBeRichText(const QString &text)': whether a
    text looks like HTML, by the first tag in it: what a QLabel asks to pick
    how it shows one.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#mightBeRichText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    bool
      True or False.
    """
    #  bool Qt::mightBeRichText(const QString &text)
    return Rituals.callFrom('QtGui', 'ritual_cute_might_be_rich_text', text)


mightBeRichText = _Function.mightBeRichText
