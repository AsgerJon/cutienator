"""
QSettingsGroup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSettingsGroup to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import builtins
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSettingsGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSettingsGroup: a plain Python object standing in
  front of one C++ QSettingsGroup.

  C++ hands a QSettingsGroup around as a copy, so every C++ QSettingsGroup
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSettingsGroup that has a ritual and that Python can
  call so far, 5 names in all: 'name', 'toString', 'isArray',
  'arraySizeGuess', 'setArrayIndex'. It can be made from Python, in 4 ways;
  see '__init__'. The data members of Qt's QSettingsGroup that Python can
  read are attributes, 3 in all: 'str', 'num', 'maxNum'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSettingsGroup::~QSettingsGroup()': the destructor: Python removes
    its C++ QSettingsGroup by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSettingsGroup is created at the first use, not by
    'QSettingsGroup(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSettingsGroup back gives a copy the ritual made for
    Python, in a new cute QSettingsGroup.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSettingsGroup'

  #  What C++ makes a QSettingsGroup of, unasked, where a QSettingsGroup is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSettingsGroup is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QSettingsGroup()'. Naming it makes this a value class: Python
  #  owns every C++ QSettingsGroup behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSettingsGroupD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSettingsGroup, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  str = Field()
  num = Field()
  maxNum = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @str.GET
  def _getStr(self) -> str:
    """
    Reads Qt's data member 'QString QSettingsGroup::str'.
    """
    #  reads the data member QString QSettingsGroup::str
    return self.uglySide.call('ritual_get_14QSettingsGroup3str')

  @num.GET
  def _getNum(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSettingsGroup::num'.
    """
    #  reads the data member qsizetype QSettingsGroup::num
    return self.uglySide.call('ritual_get_14QSettingsGroup3num')

  @maxNum.GET
  def _getMaxNum(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSettingsGroup::maxNum'.
    """
    #  reads the data member qsizetype QSettingsGroup::maxNum
    return self.uglySide.call('ritual_get_14QSettingsGroup6maxNum')

  def name(self) -> str:
    """
    Calls Qt's 'QString QSettingsGroup::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSettingsGroup::name() const
    return self.uglySide.call('ritual_ZNK14QSettingsGroup4nameEv')

  def toString(self) -> str:
    """
    Calls Qt's 'QString QSettingsGroup::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSettingsGroup::toString() const
    return self.uglySide.call('ritual_ZNK14QSettingsGroup8toStringEv')

  def isArray(self) -> bool:
    """
    Calls Qt's 'bool QSettingsGroup::isArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#isArray
    """
    #  bool QSettingsGroup::isArray() const
    return self.uglySide.call('ritual_ZNK14QSettingsGroup7isArrayEv')

  def arraySizeGuess(self) -> int:
    """
    Calls Qt's 'qsizetype QSettingsGroup::arraySizeGuess() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#arraySizeGuess
    """
    #  qsizetype QSettingsGroup::arraySizeGuess() const
    return self.uglySide.call('ritual_ZNK14QSettingsGroup14arraySizeGuessEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @str.SET
  def _setStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSettingsGroup::str'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('str', value, str)
    #  writes the data member QString QSettingsGroup::str
    self.uglySide.call('ritual_set_14QSettingsGroup3str', value)

  @num.SET
  def _setNum(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSettingsGroup::num'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('num', value, int)
    #  writes the data member qsizetype QSettingsGroup::num
    self.uglySide.call('ritual_set_14QSettingsGroup3num', value)

  @maxNum.SET
  def _setMaxNum(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSettingsGroup::maxNum'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxNum', value, int)
    #  writes the data member qsizetype QSettingsGroup::maxNum
    self.uglySide.call('ritual_set_14QSettingsGroup6maxNum', value)

  @overload(int)
  def setArrayIndex(self, i: int) -> None:
    """
    Calls Qt's 'void QSettingsGroup::setArrayIndex(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#setArrayIndex

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QSettingsGroup::setArrayIndex(qsizetype i)
    self.uglySide.call('ritual_ZN14QSettingsGroup13setArrayIndexEx', i)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSettingsGroup:
    """
    Gives a new QSettingsGroup made by Qt's copy constructor: a C++
    QSettingsGroup of its own, which Python owns, holding what this one
    holds.
    """
    return QSettingsGroup(self)

  def __deepcopy__(self, memo: dict) -> QSettingsGroup:
    """As '__copy__': C++ copies a QSettingsGroup whole."""
    return QSettingsGroup(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSettingsGroup::QSettingsGroup()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#QSettingsGroup
    """
    #  QSettingsGroup::QSettingsGroup()
    self._noteCreation(QSettingsGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSettingsGroupC1Ev',
    ))

  @overload(builtins.str)
  def __init__(self, s: str) -> None:
    """
    Notes what was given, for Qt's 'QSettingsGroup::QSettingsGroup(const
    QString &s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#QSettingsGroup

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSettingsGroup::QSettingsGroup(const QString &s)
    self._noteCreation(QSettingsGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSettingsGroupC1ERK7QString', s,
    ))

  @overload(builtins.str, bool)
  def __init__(self, s: str, guessArraySize: bool) -> None:
    """
    Notes what was given, for Qt's 'QSettingsGroup::QSettingsGroup(const
    QString &s, bool guessArraySize)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#QSettingsGroup

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    guessArraySize : bool
      Passed on as it is.
    """
    #  QSettingsGroup::QSettingsGroup(const QString &s, bool guessArraySize)
    self._noteCreation(QSettingsGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSettingsGroupC1ERK7QStringb',
        s, guessArraySize,
    ))

  @overload(THIS)
  def __init__(self, other: QSettingsGroup) -> None:
    """
    Notes what was given, for Qt's 'QSettingsGroup::QSettingsGroup(const
    QSettingsGroup &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsgroup.html#QSettingsGroup

    Parameters
    ----------

    other : QSettingsGroup
      Passed on as a value: Qt reads the C++ QSettingsGroup, which stays
      Python's own.
    """
    #  QSettingsGroup::QSettingsGroup(const QSettingsGroup &other)
    self._noteCreation(QSettingsGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSettingsGroupC1ERKS_', self._valueOf(other),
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
