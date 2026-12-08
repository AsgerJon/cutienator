"""
QDitherInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpixellayout_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDitherInfo to be private: it declares the class in a header it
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


class QDitherInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDitherInfo: a plain Python object standing in front
  of one C++ QDitherInfo.

  C++ hands a QDitherInfo around as a copy, so every C++ QDitherInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDitherInfo yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QDitherInfo that Python can read
  are attributes, 2 in all: 'x', 'y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDitherInfo::~QDitherInfo()': the destructor: Python removes its
    C++ QDitherInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDitherInfo is created at the first use, not by
    'QDitherInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDitherInfo back gives a copy the ritual made for
    Python, in a new cute QDitherInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDitherInfo'

  #  Qt's '~QDitherInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QDitherInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QDitherInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDitherInfo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> int:
    """
    Reads Qt's data member 'int QDitherInfo::x'.
    """
    #  reads the data member int QDitherInfo::x
    return self.uglySide.call('ritual_get_11QDitherInfo1x')

  @y.GET
  def _getY(self) -> int:
    """
    Reads Qt's data member 'int QDitherInfo::y'.
    """
    #  reads the data member int QDitherInfo::y
    return self.uglySide.call('ritual_get_11QDitherInfo1y')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDitherInfo::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('x', value, int)
    #  writes the data member int QDitherInfo::x
    self.uglySide.call('ritual_set_11QDitherInfo1x', value)

  @y.SET
  def _setY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDitherInfo::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('y', value, int)
    #  writes the data member int QDitherInfo::y
    self.uglySide.call('ritual_set_11QDitherInfo1y', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDitherInfo:
    """
    Gives a new QDitherInfo made by Qt's copy constructor: a C++ QDitherInfo
    of its own, which Python owns, holding what this one holds.
    """
    return QDitherInfo(self)

  def __deepcopy__(self, memo: dict) -> QDitherInfo:
    """As '__copy__': C++ copies a QDitherInfo whole."""
    return QDitherInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDitherInfo::QDitherInfo()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qditherinfo.html#QDitherInfo
    """
    #  QDitherInfo::QDitherInfo()
    self._noteCreation(QDitherInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QDitherInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDitherInfo) -> None:
    """
    Notes what was given, for Qt's 'QDitherInfo::QDitherInfo(const
    QDitherInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qditherinfo.html#QDitherInfo

    Parameters
    ----------

    other : QDitherInfo
      Passed on as a value: Qt reads the C++ QDitherInfo, which stays
      Python's own.
    """
    #  QDitherInfo::QDitherInfo(const QDitherInfo &other)
    self._noteCreation(QDitherInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QDitherInfoC1ERKS_', self._valueOf(other),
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
