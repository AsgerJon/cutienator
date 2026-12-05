"""
QQmlEnumValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlenumvalue_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlEnumValue to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQmlEnumValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlEnumValue: a plain Python object standing in
  front of one C++ QQmlEnumValue.

  C++ hands a QQmlEnumValue around as a copy, so every C++ QQmlEnumValue
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlEnumValue yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QQmlEnumValue that Python
  can read are attributes, 2 in all: 'namedValue', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlEnumValue::~QQmlEnumValue()': the destructor: Python removes
    its C++ QQmlEnumValue by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlEnumValue is created at the first use, not by
    'QQmlEnumValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlEnumValue back gives a copy the ritual made for
    Python, in a new cute QQmlEnumValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlEnumValue'

  #  Qt's '~QQmlEnumValue()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlEnumValue behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlEnumValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlEnumValue, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  namedValue = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @namedValue.GET
  def _getNamedValue(self) -> str:
    """
    Reads Qt's data member 'QString QQmlEnumValue::namedValue'.
    """
    #  reads the data member QString QQmlEnumValue::namedValue
    return self.uglySide.call('ritual_get_13QQmlEnumValue10namedValue')

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'int QQmlEnumValue::value'.
    """
    #  reads the data member int QQmlEnumValue::value
    return self.uglySide.call('ritual_get_13QQmlEnumValue5value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @namedValue.SET
  def _setNamedValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlEnumValue::namedValue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('namedValue', value, str)
    #  writes the data member QString QQmlEnumValue::namedValue
    self.uglySide.call('ritual_set_13QQmlEnumValue10namedValue', value)

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlEnumValue::value'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member int QQmlEnumValue::value
    self.uglySide.call('ritual_set_13QQmlEnumValue5value', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlEnumValue:
    """
    Gives a new QQmlEnumValue made by Qt's copy constructor: a C++
    QQmlEnumValue of its own, which Python owns, holding what this one holds.
    """
    return QQmlEnumValue(self)

  def __deepcopy__(self, memo: dict) -> QQmlEnumValue:
    """As '__copy__': C++ copies a QQmlEnumValue whole."""
    return QQmlEnumValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlEnumValue::QQmlEnumValue()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumvalue.html#QQmlEnumValue
    """
    #  QQmlEnumValue::QQmlEnumValue()
    self._noteCreation(QQmlEnumValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlEnumValueC1Ev',
    ))

  @overload(str, int)
  def __init__(self, n: str, v: int) -> None:
    """
    Notes what was given, for Qt's 'QQmlEnumValue::QQmlEnumValue(const
    QString &n, int v)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumvalue.html#QQmlEnumValue

    Parameters
    ----------

    n : str
      Passed on as it is: a QString is made of it for the call.

    v : int
      Passed on as it is.
    """
    #  QQmlEnumValue::QQmlEnumValue(const QString &n, int v)
    self._noteCreation(QQmlEnumValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlEnumValueC1ERK7QStringi', n, v,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlEnumValue) -> None:
    """
    Notes what was given, for Qt's 'QQmlEnumValue::QQmlEnumValue(const
    QQmlEnumValue &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumvalue.html#QQmlEnumValue

    Parameters
    ----------

    other : QQmlEnumValue
      Passed on as a value: Qt reads the C++ QQmlEnumValue, which stays
      Python's own.
    """
    #  QQmlEnumValue::QQmlEnumValue(const QQmlEnumValue &other)
    self._noteCreation(QQmlEnumValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlEnumValueC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QQmlEnumValue>': the list of QQmlEnumValue, which
#  'QList[QQmlEnumValue]' gives. It is made here, so that there is one as
#  soon as there can be a QQmlEnumValue.
QList.createSpecialization(
    QQmlEnumValue, 'value',
    make='ritual_list_make_QQmlEnumValue',
    add='ritual_list_add_QQmlEnumValue',
    size='ritual_list_size_QQmlEnumValue',
    at='ritual_list_at_QQmlEnumValue',
    drop='ritual_list_drop_QQmlEnumValue',
)
