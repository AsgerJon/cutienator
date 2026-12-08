"""
QmlIR::EnumValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::EnumValue to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class EnumValue(QV4.CompiledData.EnumValue):
  """
  The cute side of Qt's QmlIR::EnumValue: a plain Python object standing in
  front of one C++ QmlIR::EnumValue.

  It is built on the cute 'QV4::CompiledData::EnumValue', as Qt's
  QmlIR::EnumValue is built on Qt's QV4::CompiledData::EnumValue, and has
  everything that class has.

  C++ hands a QmlIR::EnumValue around as a copy, so every C++
  QmlIR::EnumValue behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmlIR::EnumValue yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QmlIR::EnumValue that Python
  can read are attributes, 1 in all: 'next'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::EnumValue::~EnumValue()': the destructor: Python removes its
    C++ QmlIR::EnumValue by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::EnumValue is created at the first use, not by
    'QmlIR::EnumValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::EnumValue back gives a copy the ritual made
    for Python, in a new cute QmlIR::EnumValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::EnumValue'

  #  Qt's '~QmlIR::EnumValue()'. Naming it makes this a value class: Python
  #  owns every C++ QmlIR::EnumValue behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR9EnumValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::EnumValue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[EnumValue]:
    """
    Reads Qt's data member 'QmlIR::EnumValue * QmlIR::EnumValue::next'.
    """
    #  reads the data member EnumValue * QmlIR::EnumValue::next
    address = self.uglySide.call('ritual_get_5QmlIR9EnumValue4next')
    return EnumValue._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: EnumValue) -> None:
    """
    Writes Qt's data member 'QmlIR::EnumValue * QmlIR::EnumValue::next'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (EnumValue, NoneType)):
      raise TypeException('next', value, EnumValue, NoneType)
    #  writes the data member EnumValue * QmlIR::EnumValue::next
    self.uglySide.call(
        'ritual_set_5QmlIR9EnumValue4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EnumValue:
    """
    Gives a new QmlIR::EnumValue made by Qt's copy constructor: a C++
    QmlIR::EnumValue of its own, which Python owns, holding what this one
    holds.
    """
    return EnumValue(self)

  def __deepcopy__(self, memo: dict) -> EnumValue:
    """As '__copy__': C++ copies a QmlIR::EnumValue whole."""
    return EnumValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::EnumValue::EnumValue()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-enumvalue.html#EnumValue
    """
    #  QmlIR::EnumValue::EnumValue()
    self._noteCreation(EnumValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR9EnumValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnumValue) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::EnumValue::EnumValue(const
    QmlIR::EnumValue &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-enumvalue.html#EnumValue

    Parameters
    ----------

    other : EnumValue
      Passed on as a value: Qt reads the C++ QmlIR::EnumValue, which stays
      Python's own.
    """
    #  QmlIR::EnumValue::EnumValue(const QmlIR::EnumValue &other)
    self._noteCreation(EnumValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR9EnumValueC1ERKS0_', self._valueOf(other),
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
