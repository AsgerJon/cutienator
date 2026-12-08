"""
QHttpServerHttp2Data binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerHttp2Data to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash


class QHttpServerHttp2Data(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerHttp2Data: a plain Python object standing
  in front of one C++ QHttpServerHttp2Data.

  C++ hands a QHttpServerHttp2Data around as a copy, so every C++
  QHttpServerHttp2Data behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHttpServerHttp2Data yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QHttpServerHttp2Data
  that Python can read are attributes, 4 in all: 'numberOfHeaders',
  'headersSize', 'dataSize', 'done'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerHttp2Data::~QHttpServerHttp2Data()': the destructor:
    Python removes its C++ QHttpServerHttp2Data by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QHttpServerHttp2Data is created at the first use, not by
    'QHttpServerHttp2Data(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerHttp2Data back gives a copy the ritual
    made for Python, in a new cute QHttpServerHttp2Data.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerHttp2Data'

  #  Qt's '~QHttpServerHttp2Data()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpServerHttp2Data behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QHttpServerHttp2DataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerHttp2Data, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  numberOfHeaders = Field()
  headersSize = Field()
  dataSize = Field()
  done = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numberOfHeaders.GET
  def _getNumberOfHeaders(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerHttp2Data::numberOfHeaders'.
    """
    #  reads the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
    return self.uglySide.call(
        'ritual_get_20QHttpServerHttp2Data15numberOfHeaders',
    )

  @headersSize.GET
  def _getHeadersSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerHttp2Data::headersSize'.
    """
    #  reads the data member qsizetype QHttpServerHttp2Data::headersSize
    return self.uglySide.call(
        'ritual_get_20QHttpServerHttp2Data11headersSize',
    )

  @dataSize.GET
  def _getDataSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QHttpServerHttp2Data::dataSize'.
    """
    #  reads the data member qsizetype QHttpServerHttp2Data::dataSize
    return self.uglySide.call('ritual_get_20QHttpServerHttp2Data8dataSize')

  @done.GET
  def _getDone(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpServerHttp2Data::done'.
    """
    #  reads the data member bool QHttpServerHttp2Data::done
    return self.uglySide.call('ritual_get_20QHttpServerHttp2Data4done')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numberOfHeaders.SET
  def _setNumberOfHeaders(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QHttpServerHttp2Data::numberOfHeaders'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numberOfHeaders', value, int)
    #  writes the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
    self.uglySide.call(
        'ritual_set_20QHttpServerHttp2Data15numberOfHeaders', value,
    )

  @headersSize.SET
  def _setHeadersSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerHttp2Data::headersSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('headersSize', value, int)
    #  writes the data member qsizetype QHttpServerHttp2Data::headersSize
    self.uglySide.call(
        'ritual_set_20QHttpServerHttp2Data11headersSize', value,
    )

  @dataSize.SET
  def _setDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QHttpServerHttp2Data::dataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSize', value, int)
    #  writes the data member qsizetype QHttpServerHttp2Data::dataSize
    self.uglySide.call('ritual_set_20QHttpServerHttp2Data8dataSize', value)

  @done.SET
  def _setDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpServerHttp2Data::done'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('done', value, bool)
    #  writes the data member bool QHttpServerHttp2Data::done
    self.uglySide.call('ritual_set_20QHttpServerHttp2Data4done', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerHttp2Data:
    """
    Gives a new QHttpServerHttp2Data made by Qt's copy constructor: a C++
    QHttpServerHttp2Data of its own, which Python owns, holding what this one
    holds.
    """
    return QHttpServerHttp2Data(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerHttp2Data:
    """As '__copy__': C++ copies a QHttpServerHttp2Data whole."""
    return QHttpServerHttp2Data(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerHttp2Data::QHttpServerHttp2Data()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2data.html#QHttpServerHttp2Data
    """
    #  QHttpServerHttp2Data::QHttpServerHttp2Data()
    self._noteCreation(QHttpServerHttp2Data, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN20QHttpServerHttp2DataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerHttp2Data) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerHttp2Data::QHttpServerHttp2Data(const QHttpServerHttp2Data
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverhttp2data.html#QHttpServerHttp2Data

    Parameters
    ----------

    other : QHttpServerHttp2Data
      Passed on as a value: Qt reads the C++ QHttpServerHttp2Data, which
      stays Python's own.
    """
    #  QHttpServerHttp2Data::QHttpServerHttp2Data(const QHttpServerHttp2Data
    #      &other)
    self._noteCreation(QHttpServerHttp2Data, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN20QHttpServerHttp2DataC1ERKS_',
        self._valueOf(other),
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


#  Qt's 'QHash<quint32, QHttpServerHttp2Data>', which 'QHash['quint32',
#  QHttpServerHttp2Data]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QHash.createSpecialization(
    'quint32', QHttpServerHttp2Data, 'value',
    make='ritual_map_make_QHash_quint32_QHttpServerHttp2Data',
    put='ritual_map_put_QHash_quint32_QHttpServerHttp2Data',
    size='ritual_map_size_QHash_quint32_QHttpServerHttp2Data',
    key='ritual_map_key_QHash_quint32_QHttpServerHttp2Data',
    value='ritual_map_value_QHash_quint32_QHttpServerHttp2Data',
    has='ritual_map_has_QHash_quint32_QHttpServerHttp2Data',
    get='ritual_map_get_QHash_quint32_QHttpServerHttp2Data',
    drop='ritual_map_drop_QHash_quint32_QHttpServerHttp2Data',
)
