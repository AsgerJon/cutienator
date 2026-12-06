"""
CoapExchangeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapprotocol_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means CoapExchangeData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class CoapExchangeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CoapExchangeData: a plain Python object standing in
  front of one C++ CoapExchangeData.

  C++ hands a CoapExchangeData around as a copy, so every C++
  CoapExchangeData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CoapExchangeData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's CoapExchangeData that Python
  can read are attributes, 2 in all: 'userReply', 'request'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CoapExchangeData::~CoapExchangeData()': the destructor: Python
    removes its C++ CoapExchangeData by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QCoapReply>
    CoapExchangeData::userReply': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QSharedPointer<QCoapInternalRequest>
    CoapExchangeData::request': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ CoapExchangeData is created at the first use, not by
    'CoapExchangeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CoapExchangeData back gives a copy the ritual made
    for Python, in a new cute CoapExchangeData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CoapExchangeData'

  #  Qt's '~CoapExchangeData()'. Naming it makes this a value class: Python
  #  owns every C++ CoapExchangeData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16CoapExchangeDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CoapExchangeData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  userReply = Field()
  request = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userReply.GET
  def _getUserReply(self) -> Optional[QCoapReply]:
    """
    Reads Qt's data member 'QPointer<QCoapReply>
    CoapExchangeData::userReply'.
    """
    #  reads the data member QPointer<QCoapReply> CoapExchangeData::userReply
    address = self.uglySide.call('ritual_get_16CoapExchangeData9userReply')
    from . import QCoapReply
    return QCoapReply._cuteAt(address)

  @request.GET
  def _getRequest(self) -> Optional[QCoapInternalRequest]:
    """
    Reads Qt's data member 'QSharedPointer<QCoapInternalRequest>
    CoapExchangeData::request'.
    """
    #  reads the data member QSharedPointer<QCoapInternalRequest>
    #      CoapExchangeData::request
    address = self.uglySide.call('ritual_get_16CoapExchangeData7request')
    from . import QCoapInternalRequest
    return QCoapInternalRequest._cuteShared(
        address,
        'QtCoap',
        'CoapExchangeData__qsp_QCoapInternalRequest')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CoapExchangeData:
    """
    Gives a new CoapExchangeData made by Qt's copy constructor: a C++
    CoapExchangeData of its own, which Python owns, holding what this one
    holds.
    """
    return CoapExchangeData(self)

  def __deepcopy__(self, memo: dict) -> CoapExchangeData:
    """As '__copy__': C++ copies a CoapExchangeData whole."""
    return CoapExchangeData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'CoapExchangeData::CoapExchangeData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/coapexchangedata.html#CoapExchangeData
    """
    #  CoapExchangeData::CoapExchangeData()
    self._noteCreation(CoapExchangeData, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN16CoapExchangeDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CoapExchangeData) -> None:
    """
    Notes what was given, for Qt's 'CoapExchangeData::CoapExchangeData(const
    CoapExchangeData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/coapexchangedata.html#CoapExchangeData

    Parameters
    ----------

    other : CoapExchangeData
      Passed on as a value: Qt reads the C++ CoapExchangeData, which stays
      Python's own.
    """
    #  CoapExchangeData::CoapExchangeData(const CoapExchangeData &other)
    self._noteCreation(CoapExchangeData, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN16CoapExchangeDataC1ERKS_', self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #


#  Qt's 'QMap<QByteArray, CoapExchangeData>', which 'QMap[QByteArray,
#  CoapExchangeData]' gives. It is completed here, in the file of the class
#  whose rituals it has. Qt has a name of its own for it.
from ..QtCore import QByteArray
CoapExchangeMap = QMap.createSpecialization(
    QByteArray, CoapExchangeData, 'value',
    keyCrossing='value',
    name='CoapExchangeMap',
    make='ritual_map_make_QMap_QByteArray_CoapExchangeData',
    put='ritual_map_put_QMap_QByteArray_CoapExchangeData',
    size='ritual_map_size_QMap_QByteArray_CoapExchangeData',
    key='ritual_map_key_QMap_QByteArray_CoapExchangeData',
    value='ritual_map_value_QMap_QByteArray_CoapExchangeData',
    has='ritual_map_has_QMap_QByteArray_CoapExchangeData',
    get='ritual_map_get_QMap_QByteArray_CoapExchangeData',
    drop='ritual_map_drop_QMap_QByteArray_CoapExchangeData',
)
