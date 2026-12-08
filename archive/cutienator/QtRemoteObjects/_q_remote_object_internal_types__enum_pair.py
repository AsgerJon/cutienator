"""
QRemoteObjectInternalTypes::EnumPair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::EnumPair to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class EnumPair(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::EnumPair: a plain Python
  object standing in front of one C++ QRemoteObjectInternalTypes::EnumPair.

  C++ hands a QRemoteObjectInternalTypes::EnumPair around as a copy, so every
  C++ QRemoteObjectInternalTypes::EnumPair behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::EnumPair yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::EnumPair that Python can read are attributes, 2
  in all: 'name', 'value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::EnumPair::~EnumPair()': the destructor:
    Python removes its C++ QRemoteObjectInternalTypes::EnumPair by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::EnumPair is created at the first use,
    not by 'QRemoteObjectInternalTypes::EnumPair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::EnumPair back gives a
    copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::EnumPair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::EnumPair'

  #  Qt's '~QRemoteObjectInternalTypes::EnumPair()'. Naming it makes this a
  #  value class: Python owns every C++ QRemoteObjectInternalTypes::EnumPair
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QRemoteObjectInternalTypes8EnumPairD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::EnumPair, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::EnumPair::name' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::EnumPair. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::EnumPair::name
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumPair4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int QRemoteObjectInternalTypes::EnumPair::value'.
    """
    #  reads the data member int QRemoteObjectInternalTypes::EnumPair::value
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes8EnumPair5value',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::EnumPair::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::EnumPair::name
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumPair4name',
        self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRemoteObjectInternalTypes::EnumPair::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int QRemoteObjectInternalTypes::EnumPair::value
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes8EnumPair5value', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EnumPair:
    """
    Gives a new QRemoteObjectInternalTypes::EnumPair made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::EnumPair of its own, which
    Python owns, holding what this one holds.
    """
    return EnumPair(self)

  def __deepcopy__(self, memo: dict) -> EnumPair:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::EnumPair whole."""
    return EnumPair(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::EnumPair::EnumPair()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-enumpair.html#EnumPair
    """
    #  QRemoteObjectInternalTypes::EnumPair::EnumPair()
    self._noteCreation(EnumPair, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes8EnumPairC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnumPair) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::EnumPair::EnumPair(const
    QRemoteObjectInternalTypes::EnumPair &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-enumpair.html#EnumPair

    Parameters
    ----------

    other : EnumPair
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::EnumPair, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::EnumPair::EnumPair(const
    #      QRemoteObjectInternalTypes::EnumPair &other)
    self._noteCreation(EnumPair, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes8EnumPairC1ERKS0_',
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


#  Qt's 'QList<QRemoteObjectInternalTypes::EnumPair>': the list of
#  QRemoteObjectInternalTypes::EnumPair, which 'QList[EnumPair]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QRemoteObjectInternalTypes::EnumPair.
QList.createSpecialization(
    EnumPair, 'value',
    make='ritual_list_make_QRemoteObjectInternalTypes__EnumPair',
    add='ritual_list_add_QRemoteObjectInternalTypes__EnumPair',
    size='ritual_list_size_QRemoteObjectInternalTypes__EnumPair',
    at='ritual_list_at_QRemoteObjectInternalTypes__EnumPair',
    drop='ritual_list_drop_QRemoteObjectInternalTypes__EnumPair',
)
