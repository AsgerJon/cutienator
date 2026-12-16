"""
Qt's function 'Qt::convertFromPlainText', which belongs to no class.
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
from . import WhiteSpaceMode


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  @overload(str, WhiteSpaceMode)
  def convertFromPlainText(
      plain: str,
      mode: WhiteSpaceMode = WhiteSpaceMode.WhiteSpacePre,
  ) -> str:
    """
    Calls Qt's 'QString Qt::convertFromPlainText(const QString &plain,
    Qt::WhiteSpaceMode mode)': a plain text as HTML that looks the same: its
    '<' and '&' written out, its lines kept.

    Qt's own words:
    https://doc.qt.io/qt-6/qt.html#convertFromPlainText

    Parameters
    ----------

    plain : str
      Passed on as it is: a QString is made of it for the call.

    mode : WhiteSpaceMode
      What becomes of several blanks and of long lines. Passed on as its
      number. May be left out, as in Qt: it is then
      WhiteSpaceMode.WhiteSpacePre.

    Returns
    -------

    str
      The HTML.
    """
    #  QString Qt::convertFromPlainText(const QString &plain,
    #      Qt::WhiteSpaceMode mode)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_convert_from_plain_text', plain, mode.value,
    )


convertFromPlainText = _Function.convertFromPlainText
