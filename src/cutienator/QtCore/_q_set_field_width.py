"""
Qt's function 'qSetFieldWidth', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals
from . import QTextStreamManipulator


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(int)
  def qSetFieldWidth(width: int) -> QTextStreamManipulator:
    """
    Calls Qt's 'QTextStreamManipulator qSetFieldWidth(int width)': put into a
    stream, it is the same as 'stream.setFieldWidth(width)', as in 'stream <<
    qSetFieldWidth(8) << 42'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#qSetFieldWidth

    Parameters
    ----------

    width : int
      The least number of letters of what is written after it. 0 for as many
      as it has.

    Returns
    -------

    QTextStreamManipulator
      What a program puts into a QTextStream or a QDebug.
    """
    #  QTextStreamManipulator qSetFieldWidth(int width)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QTextStreamManipulatorC2EM11QTextStreamFviEi',
        b'setFieldWidth', width,
    )
    return QTextStreamManipulator._cuteOwning(address)


qSetFieldWidth = _Function.qSetFieldWidth
