"""
Qt's function 'qSetPadChar', which belongs to no class.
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
from . import QChar, QTextStreamManipulator


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QChar)
  def qSetPadChar(ch: QChar) -> QTextStreamManipulator:
    """
    Calls Qt's 'QTextStreamManipulator qSetPadChar(QChar ch)': put into a
    stream, it is the same as 'stream.setPadChar(ch)', as in 'stream <<
    qSetPadChar('0') << qSetFieldWidth(8) << 42'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#qSetPadChar

    Parameters
    ----------

    ch : QChar
      The letter a field is filled up with; a str of one letter is taken as
      one.

    Returns
    -------

    QTextStreamManipulator
      What a program puts into a QTextStream or a QDebug.
    """
    #  QTextStreamManipulator qSetPadChar(QChar ch)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QTextStreamManipulatorC2EM11QTextStreamFv5QCharES1_',
        b'setPadChar', CuteMixin._valueOf(ch),
    )
    return QTextStreamManipulator._cuteOwning(address)


qSetPadChar = _Function.qSetPadChar
