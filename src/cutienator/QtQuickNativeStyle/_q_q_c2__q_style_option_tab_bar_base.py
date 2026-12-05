"""
QQC2::QStyleOptionTabBarBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionTabBarBase to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QStyleOptionTabBarBase(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionTabBarBase: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionTabBarBase.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionTabBarBase is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionTabBarBase around as a copy, so every C++
  QQC2::QStyleOptionTabBarBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionTabBarBase yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionTabBarBase that Python can read are attributes, 4 in all:
  'tabBarRect', 'selectedTabRect', 'documentMode', 'shape'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTabBarBase
    &QQC2::QStyleOptionTabBarBase::operator=(const QStyleOptionTabBarBase
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQC2::QStyleOptionTabBarBase::~QStyleOptionTabBarBase()': the
    destructor: Python removes its C++ QQC2::QStyleOptionTabBarBase by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionTabBarBase is created at the first use, not by
    'QQC2::QStyleOptionTabBarBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionTabBarBase back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionTabBarBase.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionTabBarBase, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ButtonPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabBarBase::ButtonPosition' of Qt, with the 2
    names Qt gives in it.
    """

    LeftSide = Kee[int](0)
    RightSide = Kee[int](1)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabBarBase::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](12)

  class TabBarPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabBarBase::TabBarPosition' of Qt, with the 4
    names Qt gives in it.
    """

    North = Kee[int](0)
    South = Kee[int](1)
    West = Kee[int](2)
    East = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionTabBarBase'

  #  What C++ makes a QQC2::QStyleOptionTabBarBase of, unasked, where a
  #  QQC2::QStyleOptionTabBarBase is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionTabBarBase is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionTabBarBase()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionTabBarBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC222QStyleOptionTabBarBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionTabBarBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  tabBarRect = Field()
  selectedTabRect = Field()
  documentMode = Field()
  shape = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabBarRect.GET
  def _getTabBarRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QStyleOptionTabBarBase::tabBarRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionTabBarBase. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRect QQC2::QStyleOptionTabBarBase::tabBarRect
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionTabBarBase10tabBarRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @selectedTabRect.GET
  def _getSelectedTabRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QQC2::QStyleOptionTabBarBase::selectedTabRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QStyleOptionTabBarBase. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect
    #      QQC2::QStyleOptionTabBarBase::selectedTabRect
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionTabBarBase15selectedTabRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionTabBarBase::documentMode'.
    """
    #  reads the data member bool QQC2::QStyleOptionTabBarBase::documentMode
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionTabBarBase12documentMode',
    )

  @shape.GET
  def _getShape(self) -> QQC2.QStyleOptionTab.Shape:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTabBarBase::shape'.
    """
    #  reads the data member QStyleOptionTab::Shape
    #      QQC2::QStyleOptionTabBarBase::shape
    return QQC2.QStyleOptionTab.Shape(self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionTabBarBase5shape',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabBarRect.SET
  def _setTabBarRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QStyleOptionTabBarBase::tabBarRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('tabBarRect', value, QRect)
    #  writes the data member QRect QQC2::QStyleOptionTabBarBase::tabBarRect
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionTabBarBase10tabBarRect',
        self._valueOf(value),
    )

  @selectedTabRect.SET
  def _setSelectedTabRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QQC2::QStyleOptionTabBarBase::selectedTabRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('selectedTabRect', value, QRect)
    #  writes the data member QRect
    #      QQC2::QStyleOptionTabBarBase::selectedTabRect
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionTabBarBase15selectedTabRect',
        self._valueOf(value),
    )

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionTabBarBase::documentMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QQC2::QStyleOptionTabBarBase::documentMode
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionTabBarBase12documentMode', value,
    )

  @shape.SET
  def _setShape(self, value: QQC2.QStyleOptionTab.Shape) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTabBarBase::shape'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQC2.QStyleOptionTab.Shape):
      raise TypeException('shape', value, QQC2.QStyleOptionTab.Shape)
    #  writes the data member QStyleOptionTab::Shape
    #      QQC2::QStyleOptionTabBarBase::shape
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionTabBarBase5shape', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTabBarBase:
    """
    Gives a new QQC2::QStyleOptionTabBarBase made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionTabBarBase of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionTabBarBase(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTabBarBase:
    """As '__copy__': C++ copies a QQC2::QStyleOptionTabBarBase whole."""
    return QStyleOptionTabBarBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabbarbase.html
    """
    #  QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase()
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionTabBarBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTabBarBase) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
    QStyleOptionTabBarBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabbarbase.html

    Parameters
    ----------

    other : QStyleOptionTabBarBase
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionTabBarBase,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
    #      QStyleOptionTabBarBase &other)
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC222QStyleOptionTabBarBaseC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabbarbase.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionTabBarBaseC1Ei',
        version,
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
