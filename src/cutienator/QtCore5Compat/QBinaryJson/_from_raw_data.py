"""
Qt's function 'QBinaryJson::fromRawData', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals
from ...QtCore import QJsonDocument
from . import DataValidation


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(bytes)
  @overload(bytes, int)
  @overload(bytes, int, DataValidation)
  def fromRawData(
      data: bytes,
      size: int = -1,
      validation: DataValidation = DataValidation.Validate,
  ) -> QJsonDocument:
    """
    Calls Qt's 'QJsonDocument QBinaryJson::fromRawData(const char *data, int
    size, DataValidation validation)': the document in the first bytes of
    some data, which Qt copies. Qt keeps its binary JSON for programs that
    have data in it; CBOR is the one for new data: see QCborValue.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjson.html#fromRawData

    Parameters
    ----------

    data : bytes
      The data.

    size : int
      How many bytes of it. May be left out: all of them.

    validation : DataValidation
      May be left out, as in Qt: the data is then checked first.
      QBinaryJson.BypassValidation reads the data unchecked: wrong data then
      ends the program, in C++ too.

    Returns
    -------

    QJsonDocument
      The document, which Python owns; one whose 'isNull()' is True where the
      data is none.

    Raises
    ------

    ValueError
      'size' is more than the data has.
    """
    if size > len(data):
      infoSpec = """The data has %d bytes, and not %d."""
      raise ValueError(infoSpec % (len(data), size))
    #  QJsonDocument QBinaryJson::fromRawData(const char *data, int size,
    #      DataValidation validation)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_from_raw_data',
        data, len(data) if size < 0 else size, validation.value,
    )
    return QJsonDocument._cuteOwning(address)


fromRawData = _Function.fromRawData
