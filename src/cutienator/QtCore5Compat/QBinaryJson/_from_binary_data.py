"""
Qt's function 'QBinaryJson::fromBinaryData', which belongs to no class.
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
from . import DataValidation


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QByteArray)
  @overload(QByteArray, DataValidation)
  def fromBinaryData(
      data: QByteArray,
      validation: DataValidation = DataValidation.Validate,
  ) -> QJsonDocument:
    """
    Calls Qt's 'QJsonDocument QBinaryJson::fromBinaryData(const QByteArray
    &data, DataValidation validation)': the document 'toBinaryData' wrote. Qt
    keeps its binary JSON for programs that have data in it; CBOR is the one
    for new data: see QCborValue.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjson.html#fromBinaryData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    validation : DataValidation
      May be left out, as in Qt: the data is then checked first.
      QBinaryJson.BypassValidation reads the data unchecked: wrong data then
      ends the program, in C++ too.

    Returns
    -------

    QJsonDocument
      The document, which Python owns; one whose 'isNull()' is True where the
      data is none.
    """
    #  QJsonDocument QBinaryJson::fromBinaryData(const QByteArray &data,
    #      DataValidation validation)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_from_binary_data',
        CuteMixin._valueOf(data), validation.value,
    )
    return QJsonDocument._cuteOwning(address)


fromBinaryData = _Function.fromBinaryData
