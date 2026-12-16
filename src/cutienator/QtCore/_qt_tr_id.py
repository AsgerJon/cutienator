"""
Qt's function 'qtTrId', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str)
  @overload(str, int)
  def qtTrId(id: str, n: int = -1) -> str:
    """
    Calls Qt's 'QString qtTrId(const char *id, int n)': the text a
    translation has for a name, by the translators installed.

    Qt's own words:
    https://doc.qt.io/qt-6/qttranslation.html#qtTrId

    Parameters
    ----------

    id : str
      The name of the text. Passed on as the bytes of the text.

    n : int
      How many of something the text is about, for '%n' in it and the form of
      the word; -1 for none. Passed on as it is. May be left out, as in Qt:
      it is then -1.

    Returns
    -------

    str
      The translation, or the name itself where there is none.
    """
    #  QString qtTrId(const char *id, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_qt_tr_id', CuteMixin._bytesOf(id), n,
    )


qtTrId = _Function.qtTrId
