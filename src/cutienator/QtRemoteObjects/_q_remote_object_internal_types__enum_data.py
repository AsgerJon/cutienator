"""
QRemoteObjectInternalTypes::EnumData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::EnumData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class EnumData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::EnumData: a plain Python
  object standing in front of one C++ QRemoteObjectInternalTypes::EnumData.

  C++ hands a QRemoteObjectInternalTypes::EnumData around as a copy, so every
  C++ QRemoteObjectInternalTypes::EnumData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::EnumData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::EnumData that Python can read are attributes, 6
  in all: 'name', 'isFlag', 'isScoped', 'keyCount', 'size', 'values'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::EnumData::~EnumData()': the destructor:
    Python removes its C++ QRemoteObjectInternalTypes::EnumData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::EnumData is created at the first use,
    not by 'QRemoteObjectInternalTypes::EnumData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::EnumData back gives a
    copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::EnumData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::EnumData'

  #  Qt's '~QRemoteObjectInternalTypes::EnumData()'. Naming it makes this a
  #  value class: Python owns every C++ QRemoteObjectInternalTypes::EnumData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QRemoteObjectInternalTypes8EnumDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::EnumData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  isFlag = Field()
  isScoped = Field()
  keyCount = Field()
  size = Field()
  values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::EnumData::name' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::EnumData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::EnumData::name
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @isFlag.GET
  def _getIsFlag(self) -> bool:
    """
    Reads Qt's data member 'bool
    QRemoteObjectInternalTypes::EnumData::isFlag'.
    """
    #  reads the data member bool
    #      QRemoteObjectInternalTypes::EnumData::isFlag
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData6isFlag',
    )

  @isScoped.GET
  def _getIsScoped(self) -> bool:
    """
    Reads Qt's data member 'bool
    QRemoteObjectInternalTypes::EnumData::isScoped'.
    """
    #  reads the data member bool
    #      QRemoteObjectInternalTypes::EnumData::isScoped
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData8isScoped',
    )

  @keyCount.GET
  def _getKeyCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRemoteObjectInternalTypes::EnumData::keyCount'.
    """
    #  reads the data member quint32
    #      QRemoteObjectInternalTypes::EnumData::keyCount
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData8keyCount',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRemoteObjectInternalTypes::EnumData::size'.
    """
    #  reads the data member quint32
    #      QRemoteObjectInternalTypes::EnumData::size
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData4size',
    )

  @values.GET
  def _getValues(self) -> QList[QRemoteObjectInternalTypes.EnumPair]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::EnumPair>
    QRemoteObjectInternalTypes::EnumData::values' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::EnumData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<EnumPair>
    #      QRemoteObjectInternalTypes::EnumData::values
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumData6values',
    )
    return QList[QRemoteObjectInternalTypes.EnumPair]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::EnumData::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::EnumData::name
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData4name',
        self._valueOf(value),
    )

  @isFlag.SET
  def _setIsFlag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QRemoteObjectInternalTypes::EnumData::isFlag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFlag', value, bool)
    #  writes the data member bool
    #      QRemoteObjectInternalTypes::EnumData::isFlag
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData6isFlag', value,
    )

  @isScoped.SET
  def _setIsScoped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QRemoteObjectInternalTypes::EnumData::isScoped'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isScoped', value, bool)
    #  writes the data member bool
    #      QRemoteObjectInternalTypes::EnumData::isScoped
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData8isScoped', value,
    )

  @keyCount.SET
  def _setKeyCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRemoteObjectInternalTypes::EnumData::keyCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyCount', value, int)
    #  writes the data member quint32
    #      QRemoteObjectInternalTypes::EnumData::keyCount
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData8keyCount', value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRemoteObjectInternalTypes::EnumData::size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member quint32
    #      QRemoteObjectInternalTypes::EnumData::size
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData4size', value,
    )

  @values.SET
  def _setValues(
      self,
      value: QList[QRemoteObjectInternalTypes.EnumPair],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::EnumPair>
    QRemoteObjectInternalTypes::EnumData::values'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.EnumPair](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.EnumPair]):
      raise TypeException(
          'values', value, QList[QRemoteObjectInternalTypes.EnumPair])
    #  writes the data member QList<EnumPair>
    #      QRemoteObjectInternalTypes::EnumData::values
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumData6values',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EnumData:
    """
    Gives a new QRemoteObjectInternalTypes::EnumData made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::EnumData of its own, which
    Python owns, holding what this one holds.
    """
    return EnumData(self)

  def __deepcopy__(self, memo: dict) -> EnumData:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::EnumData whole."""
    return EnumData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::EnumData::EnumData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-enumdata.html#EnumData
    """
    #  QRemoteObjectInternalTypes::EnumData::EnumData()
    self._noteCreation(EnumData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes8EnumDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnumData) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::EnumData::EnumData(const
    QRemoteObjectInternalTypes::EnumData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-enumdata.html#EnumData

    Parameters
    ----------

    other : EnumData
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::EnumData, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::EnumData::EnumData(const
    #      QRemoteObjectInternalTypes::EnumData &other)
    self._noteCreation(EnumData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes8EnumDataC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectInternalTypes::EnumData>': the list of
#  QRemoteObjectInternalTypes::EnumData, which 'QList[EnumData]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QRemoteObjectInternalTypes::EnumData.
QList.createSpecialization(
    EnumData, 'value',
    make='ritual_list_make_QRemoteObjectInternalTypes__EnumData',
    add='ritual_list_add_QRemoteObjectInternalTypes__EnumData',
    size='ritual_list_size_QRemoteObjectInternalTypes__EnumData',
    at='ritual_list_at_QRemoteObjectInternalTypes__EnumData',
    drop='ritual_list_drop_QRemoteObjectInternalTypes__EnumData',
)
