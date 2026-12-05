"""
QEdidParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qedidparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QEdidParser to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QEdidParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEdidParser: a plain Python object standing in front
  of one C++ QEdidParser.

  C++ hands a QEdidParser around as a copy, so every C++ QEdidParser behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QEdidParser that has a ritual and that Python can
  call so far, 2 names in all: 'parse', 'parseEdidString'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QEdidParser that Python can read are attributes, 12 in all: 'identifier',
  'manufacturer', 'model', 'serialNumber', 'physicalSize', 'gamma',
  'redChromaticity', 'greenChromaticity', 'blueChromaticity',
  'whiteChromaticity', 'sRgb', 'useTables'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEdidParser::~QEdidParser()': the destructor: Python removes its
    C++ QEdidParser by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QEdidParser is created at the first use, not by
    'QEdidParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEdidParser back gives a copy the ritual made for
    Python, in a new cute QEdidParser.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEdidParser'

  #  Qt's '~QEdidParser()'. Naming it makes this a value class: Python owns
  #  every C++ QEdidParser behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QEdidParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEdidParser, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  identifier = Field()
  manufacturer = Field()
  model = Field()
  serialNumber = Field()
  physicalSize = Field()
  gamma = Field()
  redChromaticity = Field()
  greenChromaticity = Field()
  blueChromaticity = Field()
  whiteChromaticity = Field()
  sRgb = Field()
  useTables = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.GET
  def _getIdentifier(self) -> str:
    """
    Reads Qt's data member 'QString QEdidParser::identifier'.
    """
    #  reads the data member QString QEdidParser::identifier
    return self.uglySide.call('ritual_get_11QEdidParser10identifier')

  @manufacturer.GET
  def _getManufacturer(self) -> str:
    """
    Reads Qt's data member 'QString QEdidParser::manufacturer'.
    """
    #  reads the data member QString QEdidParser::manufacturer
    return self.uglySide.call('ritual_get_11QEdidParser12manufacturer')

  @model.GET
  def _getModel(self) -> str:
    """
    Reads Qt's data member 'QString QEdidParser::model'.
    """
    #  reads the data member QString QEdidParser::model
    return self.uglySide.call('ritual_get_11QEdidParser5model')

  @serialNumber.GET
  def _getSerialNumber(self) -> str:
    """
    Reads Qt's data member 'QString QEdidParser::serialNumber'.
    """
    #  reads the data member QString QEdidParser::serialNumber
    return self.uglySide.call('ritual_get_11QEdidParser12serialNumber')

  @physicalSize.GET
  def _getPhysicalSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QEdidParser::physicalSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QEdidParser. It keeps this object alive while it is held.
    """
    #  reads the data member QSizeF QEdidParser::physicalSize
    address = self.uglySide.call('ritual_get_11QEdidParser12physicalSize')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @gamma.GET
  def _getGamma(self) -> float:
    """
    Reads Qt's data member 'qreal QEdidParser::gamma'.
    """
    #  reads the data member qreal QEdidParser::gamma
    return self.uglySide.call('ritual_get_11QEdidParser5gamma')

  @redChromaticity.GET
  def _getRedChromaticity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEdidParser::redChromaticity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEdidParser. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QEdidParser::redChromaticity
    address = self.uglySide.call('ritual_get_11QEdidParser15redChromaticity')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @greenChromaticity.GET
  def _getGreenChromaticity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEdidParser::greenChromaticity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEdidParser. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QEdidParser::greenChromaticity
    address = self.uglySide.call(
        'ritual_get_11QEdidParser17greenChromaticity',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @blueChromaticity.GET
  def _getBlueChromaticity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEdidParser::blueChromaticity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEdidParser. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QEdidParser::blueChromaticity
    address = self.uglySide.call(
        'ritual_get_11QEdidParser16blueChromaticity',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @whiteChromaticity.GET
  def _getWhiteChromaticity(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QEdidParser::whiteChromaticity' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QEdidParser. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QEdidParser::whiteChromaticity
    address = self.uglySide.call(
        'ritual_get_11QEdidParser17whiteChromaticity',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @sRgb.GET
  def _getSRgb(self) -> bool:
    """
    Reads Qt's data member 'bool QEdidParser::sRgb'.
    """
    #  reads the data member bool QEdidParser::sRgb
    return self.uglySide.call('ritual_get_11QEdidParser4sRgb')

  @useTables.GET
  def _getUseTables(self) -> bool:
    """
    Reads Qt's data member 'bool QEdidParser::useTables'.
    """
    #  reads the data member bool QEdidParser::useTables
    return self.uglySide.call('ritual_get_11QEdidParser9useTables')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.SET
  def _setIdentifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QEdidParser::identifier'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('identifier', value, str)
    #  writes the data member QString QEdidParser::identifier
    self.uglySide.call('ritual_set_11QEdidParser10identifier', value)

  @manufacturer.SET
  def _setManufacturer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QEdidParser::manufacturer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('manufacturer', value, str)
    #  writes the data member QString QEdidParser::manufacturer
    self.uglySide.call('ritual_set_11QEdidParser12manufacturer', value)

  @model.SET
  def _setModel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QEdidParser::model'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('model', value, str)
    #  writes the data member QString QEdidParser::model
    self.uglySide.call('ritual_set_11QEdidParser5model', value)

  @serialNumber.SET
  def _setSerialNumber(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QEdidParser::serialNumber'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('serialNumber', value, str)
    #  writes the data member QString QEdidParser::serialNumber
    self.uglySide.call('ritual_set_11QEdidParser12serialNumber', value)

  @physicalSize.SET
  def _setPhysicalSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QEdidParser::physicalSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('physicalSize', value, QSizeF)
    #  writes the data member QSizeF QEdidParser::physicalSize
    self.uglySide.call(
        'ritual_set_11QEdidParser12physicalSize', self._valueOf(value),
    )

  @gamma.SET
  def _setGamma(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QEdidParser::gamma'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('gamma', value, int, float)
    #  writes the data member qreal QEdidParser::gamma
    self.uglySide.call('ritual_set_11QEdidParser5gamma', value)

  @redChromaticity.SET
  def _setRedChromaticity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEdidParser::redChromaticity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('redChromaticity', value, QPointF)
    #  writes the data member QPointF QEdidParser::redChromaticity
    self.uglySide.call(
        'ritual_set_11QEdidParser15redChromaticity',
        self._valueOf(value, 'QPointF'),
    )

  @greenChromaticity.SET
  def _setGreenChromaticity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEdidParser::greenChromaticity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('greenChromaticity', value, QPointF)
    #  writes the data member QPointF QEdidParser::greenChromaticity
    self.uglySide.call(
        'ritual_set_11QEdidParser17greenChromaticity',
        self._valueOf(value, 'QPointF'),
    )

  @blueChromaticity.SET
  def _setBlueChromaticity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEdidParser::blueChromaticity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('blueChromaticity', value, QPointF)
    #  writes the data member QPointF QEdidParser::blueChromaticity
    self.uglySide.call(
        'ritual_set_11QEdidParser16blueChromaticity',
        self._valueOf(value, 'QPointF'),
    )

  @whiteChromaticity.SET
  def _setWhiteChromaticity(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QEdidParser::whiteChromaticity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('whiteChromaticity', value, QPointF)
    #  writes the data member QPointF QEdidParser::whiteChromaticity
    self.uglySide.call(
        'ritual_set_11QEdidParser17whiteChromaticity',
        self._valueOf(value, 'QPointF'),
    )

  @sRgb.SET
  def _setSRgb(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEdidParser::sRgb'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sRgb', value, bool)
    #  writes the data member bool QEdidParser::sRgb
    self.uglySide.call('ritual_set_11QEdidParser4sRgb', value)

  @useTables.SET
  def _setUseTables(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEdidParser::useTables'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useTables', value, bool)
    #  writes the data member bool QEdidParser::useTables
    self.uglySide.call('ritual_set_11QEdidParser9useTables', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QEdidParser:
    """
    Gives a new QEdidParser made by Qt's copy constructor: a C++ QEdidParser
    of its own, which Python owns, holding what this one holds.
    """
    return QEdidParser(self)

  def __deepcopy__(self, memo: dict) -> QEdidParser:
    """As '__copy__': C++ copies a QEdidParser whole."""
    return QEdidParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QEdidParser::QEdidParser()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qedidparser.html#QEdidParser
    """
    #  QEdidParser::QEdidParser()
    self._noteCreation(QEdidParser, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QEdidParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEdidParser) -> None:
    """
    Notes what was given, for Qt's 'QEdidParser::QEdidParser(const
    QEdidParser &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qedidparser.html#QEdidParser

    Parameters
    ----------

    other : QEdidParser
      Passed on as a value: Qt reads the C++ QEdidParser, which stays
      Python's own.
    """
    #  QEdidParser::QEdidParser(const QEdidParser &other)
    self._noteCreation(QEdidParser, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QEdidParserC1ERKS_', self._valueOf(other),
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

  @overload(QByteArray)
  def parse(self, blob: QByteArray) -> bool:
    """
    Calls Qt's 'bool QEdidParser::parse(const QByteArray &blob)'.

    Qt's own words: https://doc.qt.io/qt-6/qedidparser.html#parse

    Parameters
    ----------

    blob : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QEdidParser::parse(const QByteArray &blob)
    return self.uglySide.call(
        'ritual_ZN11QEdidParser5parseERK10QByteArray', self._valueOf(blob),
    )

  @overload(object)
  def parseEdidString(self, data: object) -> str:
    """
    Calls Qt's 'QString QEdidParser::parseEdidString(const quint8 *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qedidparser.html#parseEdidString

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QEdidParser::parseEdidString(const quint8 *data)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    return self.uglySide.call(
        'ritual_ZN11QEdidParser15parseEdidStringEPKh', data[0],
    )
