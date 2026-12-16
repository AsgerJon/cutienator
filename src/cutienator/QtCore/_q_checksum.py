"""
Qt's function 'qChecksum', which belongs to no class.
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
from . import QByteArrayView, Qt


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QByteArrayView)
  @overload(QByteArrayView, Qt.ChecksumType)
  def qChecksum(
      data: QByteArrayView,
      standard: Qt.ChecksumType = Qt.ChecksumType.ChecksumIso3309,
  ) -> int:
    """
    Calls Qt's 'quint16 qChecksum(QByteArrayView data, Qt::ChecksumType
    standard)': a sum of 16 bits (CRC-16) over bytes.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearray.html#qChecksum

    Parameters
    ----------

    data : QByteArrayView
      The bytes. Passed on as a value: Qt reads the C++ QByteArrayView, which
      stays Python's own.

    standard : Qt.ChecksumType
      Which sum. Passed on as its number. May be left out, as in Qt: it is
      then Qt.ChecksumType.ChecksumIso3309.

    Returns
    -------

    int
      From 0 to 65535.
    """
    #  quint16 qChecksum(QByteArrayView data, Qt::ChecksumType standard)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_checksum', CuteMixin._valueOf(data),
        standard.value,
    )


qChecksum = _Function.qChecksum
