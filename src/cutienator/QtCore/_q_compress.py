"""
Qt's function 'qCompress', which belongs to no class.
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
from . import QByteArray


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QByteArray)
  @overload(QByteArray, int)
  def qCompress(data: QByteArray, compressionLevel: int = -1) -> QByteArray:
    """
    Calls Qt's 'QByteArray qCompress(const QByteArray &data, int
    compressionLevel)': packs bytes, as zlib does, behind four bytes with
    their number.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearray.html#qCompress

    Parameters
    ----------

    data : QByteArray
      The bytes. Passed on as a value: Qt reads the C++ QByteArray, which
      stays Python's own.

    compressionLevel : int
      From 0, as they are, to 9, the smallest; -1 for what zlib takes by
      itself. Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QByteArray
      A new cute QByteArray around what Qt gave back, which Python owns.
    """
    #  QByteArray qCompress(const QByteArray &data, int compressionLevel)
    return QByteArray._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_q_compress', CuteMixin._valueOf(data),
        compressionLevel,
    ))


qCompress = _Function.qCompress
