"""
QV4::CompiledData::Enum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Enum to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Enum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Enum: a plain Python object
  standing in front of one C++ QV4::CompiledData::Enum.

  C++ hands a QV4::CompiledData::Enum around as a copy, so every C++
  QV4::CompiledData::Enum behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::Enum that has a ritual and that
  Python can call so far, 5 names in all: 'enumValueAt', 'calculateSize',
  'enumValuesBegin', 'enumValuesEnd', 'enumValueCount'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::Enum that Python can read are attributes, 1 in all:
  'location'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::Enum::~Enum()': the destructor: Python removes
    its C++ QV4::CompiledData::Enum by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Enum is created at the first use, not by
    'QV4::CompiledData::Enum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Enum back gives a copy the ritual
    made for Python, in a new cute QV4::CompiledData::Enum.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def calculateSize(nEnumValues: int) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::Enum::calculateSize(int nEnumValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-enum.html#calculateSize

    Parameters
    ----------

    nEnumValues : int
      Passed on as it is.
    """
    #  int QV4::CompiledData::Enum::calculateSize(int nEnumValues)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData4Enum13calculateSizeEi',
        nEnumValues,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Enum'

  #  Qt's '~QV4::CompiledData::Enum()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::CompiledData::Enum behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData4EnumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Enum, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Enum::location' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::CompiledData::Enum. It keeps this object alive while it is held.
    """
    #  reads the data member Location QV4::CompiledData::Enum::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData4Enum8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @overload(int)
  def enumValueAt(self, idx: int) -> Optional[QV4.CompiledData.EnumValue]:
    """
    Calls Qt's 'const EnumValue *QV4::CompiledData::Enum::enumValueAt(int
    idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-enum.html#enumValueAt

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.CompiledData.EnumValue]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const EnumValue *QV4::CompiledData::Enum::enumValueAt(int idx) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData4Enum11enumValueAtEi', idx,
    )
    return QV4.CompiledData.EnumValue._cuteAt(address)

  def enumValuesBegin(self) -> Optional[QV4.CompiledData.EnumValue]:
    """
    Calls Qt's 'const EnumValue *QV4::CompiledData::Enum::enumValuesBegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-enum.html#enumValuesBegin

    Returns
    -------

    Optional[QV4.CompiledData.EnumValue]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const EnumValue *QV4::CompiledData::Enum::enumValuesBegin() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData4Enum15enumValuesBeginEv',
    )
    return QV4.CompiledData.EnumValue._cuteAt(address)

  def enumValuesEnd(self) -> Optional[QV4.CompiledData.EnumValue]:
    """
    Calls Qt's 'const EnumValue *QV4::CompiledData::Enum::enumValuesEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-enum.html#enumValuesEnd

    Returns
    -------

    Optional[QV4.CompiledData.EnumValue]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const EnumValue *QV4::CompiledData::Enum::enumValuesEnd() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData4Enum13enumValuesEndEv',
    )
    return QV4.CompiledData.EnumValue._cuteAt(address)

  def enumValueCount(self) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::Enum::enumValueCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-enum.html#enumValueCount
    """
    #  int QV4::CompiledData::Enum::enumValueCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData4Enum14enumValueCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Enum::location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location QV4::CompiledData::Enum::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData4Enum8location', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Enum:
    """
    Gives a new QV4::CompiledData::Enum made by Qt's copy constructor: a C++
    QV4::CompiledData::Enum of its own, which Python owns, holding what this
    one holds.
    """
    return Enum(self)

  def __deepcopy__(self, memo: dict) -> Enum:
    """As '__copy__': C++ copies a QV4::CompiledData::Enum whole."""
    return Enum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Enum::Enum()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compileddata-enum.html#Enum
    """
    #  QV4::CompiledData::Enum::Enum()
    self._noteCreation(Enum, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData4EnumC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Enum) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Enum::Enum(const
    QV4::CompiledData::Enum &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compileddata-enum.html#Enum

    Parameters
    ----------

    other : Enum
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Enum, which
      stays Python's own.
    """
    #  QV4::CompiledData::Enum::Enum(const QV4::CompiledData::Enum &other)
    self._noteCreation(Enum, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData4EnumC1ERKS1_',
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
