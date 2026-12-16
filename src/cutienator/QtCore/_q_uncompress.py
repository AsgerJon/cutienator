"""
Qt's function 'qUncompress', which belongs to no class.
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
  def qUncompress(data: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray qUncompress(const QByteArray &data)': unpacks what
    'qCompress' packed.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearray.html#qUncompress

    Parameters
    ----------

    data : QByteArray
      The bytes. Passed on as a value: Qt reads the C++ QByteArray, which
      stays Python's own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around what Qt gave back, which Python owns:
      empty, with a warning of Qt's, where the bytes were not packed so.
    """
    #  QByteArray qUncompress(const QByteArray &data)
    return QByteArray._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_q_uncompress', CuteMixin._valueOf(data),
    ))


qUncompress = _Function.qUncompress
