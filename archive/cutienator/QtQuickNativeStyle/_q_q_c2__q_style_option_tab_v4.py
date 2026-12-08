"""
QQC2::QStyleOptionTabV4 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionTabV4 to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QQC2


class QStyleOptionTabV4(QQC2.QStyleOptionTab):
  """
  The cute side of Qt's QQC2::QStyleOptionTabV4: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionTabV4.

  It is built on the cute 'QQC2::QStyleOptionTab', as Qt's
  QQC2::QStyleOptionTabV4 is built on Qt's QQC2::QStyleOptionTab, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionTabV4 around as a copy, so every C++
  QQC2::QStyleOptionTabV4 behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionTabV4 yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionTabV4 that Python can read are attributes, 1 in all:
  'tabIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QStyleOptionTabV4::~QStyleOptionTabV4()': the destructor:
    Python removes its C++ QQC2::QStyleOptionTabV4 by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionTabV4 is created at the first use, not by
    'QQC2::QStyleOptionTabV4(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionTabV4 back gives a copy the ritual
    made for Python, in a new cute QQC2::QStyleOptionTabV4.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionTabV4, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabV4::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionTabV4'

  #  Qt's '~QQC2::QStyleOptionTabV4()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionTabV4 behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC217QStyleOptionTabV4D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionTabV4, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tabIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabIndex.GET
  def _getTabIndex(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionTabV4::tabIndex'.
    """
    #  reads the data member int QQC2::QStyleOptionTabV4::tabIndex
    return self.uglySide.call('ritual_get_4QQC217QStyleOptionTabV48tabIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabIndex.SET
  def _setTabIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionTabV4::tabIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabIndex', value, int)
    #  writes the data member int QQC2::QStyleOptionTabV4::tabIndex
    self.uglySide.call('ritual_set_4QQC217QStyleOptionTabV48tabIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTabV4:
    """
    Gives a new QQC2::QStyleOptionTabV4 made by Qt's copy constructor: a C++
    QQC2::QStyleOptionTabV4 of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionTabV4(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTabV4:
    """As '__copy__': C++ copies a QQC2::QStyleOptionTabV4 whole."""
    return QStyleOptionTabV4(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabV4::QStyleOptionTabV4()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabv4.html#QStyleOptionTabV4
    """
    #  QQC2::QStyleOptionTabV4::QStyleOptionTabV4()
    self._noteCreation(QStyleOptionTabV4, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC217QStyleOptionTabV4C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTabV4) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabV4::QStyleOptionTabV4(const QQC2::QStyleOptionTabV4
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabv4.html#QStyleOptionTabV4

    Parameters
    ----------

    other : QStyleOptionTabV4
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionTabV4, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionTabV4::QStyleOptionTabV4(const
    #      QQC2::QStyleOptionTabV4 &other)
    self._noteCreation(QStyleOptionTabV4, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC217QStyleOptionTabV4C1ERKS0_',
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
