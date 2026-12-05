"""
QQC2::QStyleOptionTabWidgetFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionTabWidgetFrame to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class QStyleOptionTabWidgetFrame(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionTabWidgetFrame: a plain Python
  object standing in front of one C++ QQC2::QStyleOptionTabWidgetFrame.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionTabWidgetFrame is built on Qt's QQC2::QStyleOption, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionTabWidgetFrame around as a copy, so every C++
  QQC2::QStyleOptionTabWidgetFrame behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionTabWidgetFrame yet. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionTabWidgetFrame that Python can read are attributes, 8 in
  all: 'lineWidth', 'midLineWidth', 'shape', 'tabBarSize',
  'rightCornerWidgetSize', 'leftCornerWidgetSize', 'tabBarRect',
  'selectedTabRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTabWidgetFrame
    &QQC2::QStyleOptionTabWidgetFrame::operator=(const
    QStyleOptionTabWidgetFrame &a0)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QQC2::QStyleOptionTabWidgetFrame::~QStyleOptionTabWidgetFrame()':
    the destructor: Python removes its C++ QQC2::QStyleOptionTabWidgetFrame
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionTabWidgetFrame is created at the first use, not
    by 'QQC2::QStyleOptionTabWidgetFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionTabWidgetFrame back gives a copy
    the ritual made for Python, in a new cute
    QQC2::QStyleOptionTabWidgetFrame.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionTabWidgetFrame, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabWidgetFrame::StyleOptionType' of Qt, with
    the 1 names Qt gives in it.
    """

    Type = Kee[int](11)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTabWidgetFrame::StyleOptionVersion' of Qt,
    with the 1 names Qt gives in it.
    """

    Version = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionTabWidgetFrame'

  #  What C++ makes a QQC2::QStyleOptionTabWidgetFrame of, unasked, where a
  #  QQC2::QStyleOptionTabWidgetFrame is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionTabWidgetFrame is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionTabWidgetFrame()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionTabWidgetFrame behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC226QStyleOptionTabWidgetFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionTabWidgetFrame, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lineWidth = Field()
  midLineWidth = Field()
  shape = Field()
  tabBarSize = Field()
  rightCornerWidgetSize = Field()
  leftCornerWidgetSize = Field()
  tabBarRect = Field()
  selectedTabRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionTabWidgetFrame::lineWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
    return self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame9lineWidth',
    )

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int
    QQC2::QStyleOptionTabWidgetFrame::midLineWidth'.
    """
    #  reads the data member int
    #      QQC2::QStyleOptionTabWidgetFrame::midLineWidth
    return self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame12midLineWidth',
    )

  @shape.GET
  def _getShape(self) -> QQC2.QStyleOptionTab.Shape:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTabWidgetFrame::shape'.
    """
    #  reads the data member QStyleOptionTab::Shape
    #      QQC2::QStyleOptionTabWidgetFrame::shape
    return QQC2.QStyleOptionTab.Shape(self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame5shape',
    ))

  @tabBarSize.GET
  def _getTabBarSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::tabBarSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QStyleOptionTabWidgetFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::tabBarSize
    address = self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @rightCornerWidgetSize.GET
  def _getRightCornerWidgetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionTabWidgetFrame. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
    address = self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSiz'
        'e',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @leftCornerWidgetSize.GET
  def _getLeftCornerWidgetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQC2::QStyleOptionTabWidgetFrame. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
    address = self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @tabBarRect.GET
  def _getTabBarRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QQC2::QStyleOptionTabWidgetFrame::tabBarRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QStyleOptionTabWidgetFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect
    #      QQC2::QStyleOptionTabWidgetFrame::tabBarRect
    address = self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @selectedTabRect.GET
  def _getSelectedTabRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QQC2::QStyleOptionTabWidgetFrame::selectedTabRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQC2::QStyleOptionTabWidgetFrame. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect
    #      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
    address = self.uglySide.call(
        'ritual_get_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQC2::QStyleOptionTabWidgetFrame::lineWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame9lineWidth', value,
    )

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQC2::QStyleOptionTabWidgetFrame::midLineWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int
    #      QQC2::QStyleOptionTabWidgetFrame::midLineWidth
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame12midLineWidth', value,
    )

  @shape.SET
  def _setShape(self, value: QQC2.QStyleOptionTab.Shape) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTabWidgetFrame::shape'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQC2.QStyleOptionTab.Shape):
      raise TypeException('shape', value, QQC2.QStyleOptionTab.Shape)
    #  writes the data member QStyleOptionTab::Shape
    #      QQC2::QStyleOptionTabWidgetFrame::shape
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame5shape', value.value,
    )

  @tabBarSize.SET
  def _setTabBarSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::tabBarSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('tabBarSize', value, QSize)
    #  writes the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::tabBarSize
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarSize',
        self._valueOf(value),
    )

  @rightCornerWidgetSize.SET
  def _setRightCornerWidgetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('rightCornerWidgetSize', value, QSize)
    #  writes the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSiz'
        'e',
        self._valueOf(value),
    )

  @leftCornerWidgetSize.SET
  def _setLeftCornerWidgetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('leftCornerWidgetSize', value, QSize)
    #  writes the data member QSize
    #      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize',
        self._valueOf(value),
    )

  @tabBarRect.SET
  def _setTabBarRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QQC2::QStyleOptionTabWidgetFrame::tabBarRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('tabBarRect', value, QRect)
    #  writes the data member QRect
    #      QQC2::QStyleOptionTabWidgetFrame::tabBarRect
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarRect',
        self._valueOf(value),
    )

  @selectedTabRect.SET
  def _setSelectedTabRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QQC2::QStyleOptionTabWidgetFrame::selectedTabRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('selectedTabRect', value, QRect)
    #  writes the data member QRect
    #      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
    self.uglySide.call(
        'ritual_set_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTabWidgetFrame:
    """
    Gives a new QQC2::QStyleOptionTabWidgetFrame made by Qt's copy
    constructor: a C++ QQC2::QStyleOptionTabWidgetFrame of its own, which
    Python owns, holding what this one holds.
    """
    return QStyleOptionTabWidgetFrame(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTabWidgetFrame:
    """As '__copy__': C++ copies a QQC2::QStyleOptionTabWidgetFrame whole."""
    return QStyleOptionTabWidgetFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabwidgetframe.html
    """
    #  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTabWidgetFrame) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
    QStyleOptionTabWidgetFrame &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabwidgetframe.html

    Parameters
    ----------

    other : QStyleOptionTabWidgetFrame
      Passed on as a value: Qt reads the C++
      QQC2::QStyleOptionTabWidgetFrame, which stays Python's own.
    """
    #  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
    #      QStyleOptionTabWidgetFrame &other)
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int
    version)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontabwidgetframe.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int
    #      version)
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1Ei',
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
