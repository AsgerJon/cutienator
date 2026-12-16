"""
Qt's function 'qSetRealNumberPrecision', which belongs to no class.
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
  def qSetRealNumberPrecision(precision: int) -> QTextStreamManipulator:
    """
    Calls Qt's 'QTextStreamManipulator qSetRealNumberPrecision(int
    precision)': put into a stream, it is the same as
    'stream.setRealNumberPrecision(precision)', as in 'stream <<
    qSetRealNumberPrecision(12) << 0.1'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstream.html#qSetRealNumberPrecision

    Parameters
    ----------

    precision : int
      The number of digits of a number with a fraction, as the notation of
      the stream counts them.

    Returns
    -------

    QTextStreamManipulator
      What a program puts into a QTextStream or a QDebug.
    """
    #  QTextStreamManipulator qSetRealNumberPrecision(int precision)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QTextStreamManipulatorC2EM11QTextStreamFviEi',
        b'setRealNumberPrecision', precision,
    )
    return QTextStreamManipulator._cuteOwning(address)


qSetRealNumberPrecision = _Function.qSetRealNumberPrecision
