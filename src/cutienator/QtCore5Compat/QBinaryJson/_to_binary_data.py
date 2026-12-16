"""
Qt's function 'QBinaryJson::toBinaryData', which belongs to no class.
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
  def toBinaryData(document: QJsonDocument) -> QByteArray:
    """
    Calls Qt's 'QByteArray QBinaryJson::toBinaryData(const QJsonDocument
    &document)': the document in Qt's binary JSON. Qt keeps its binary JSON
    for programs that have data in it; CBOR is the one for new data: see
    QCborValue.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjson.html#toBinaryData

    Parameters
    ----------

    document : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    QByteArray
      The data, which Python owns; empty for a document of nothing.
    """
    #  QByteArray QBinaryJson::toBinaryData(const QJsonDocument &document)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_to_binary_data',
        CuteMixin._valueOf(document),
    )
    return QByteArray._cuteOwning(address)


toBinaryData = _Function.toBinaryData
