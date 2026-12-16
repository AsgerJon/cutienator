"""
Qt's function 'QBinaryJson::toRawData', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from ...QtCore import QByteArray, QJsonDocument


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QJsonDocument)
  def toRawData(document: QJsonDocument) -> bytes:
    """
    Calls Qt's 'const char *QBinaryJson::toRawData(const QJsonDocument
    &document, int *size)', which Qt deprecates since Qt 6.12 for
    'toBinaryData' and which says so in a warning each time. C++ gets the
    address of memory it has to free and its size; here both are the bytes,
    and the memory is freed.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjson-obsolete.html#toRawData

    Parameters
    ----------

    document : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    bytes
      The data; none for a document of nothing.
    """
    #  const char *QBinaryJson::toRawData(const QJsonDocument &document,
    #      int *size)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_to_raw_data',
        CuteMixin._valueOf(document),
    )
    return bytes(QByteArray._cuteOwning(address).data())


toRawData = _Function.toRawData
