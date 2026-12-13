"""
QStyleOptionTabWidgetFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QStyleOption, QTabBar


class QStyleOptionTabWidgetFrame(QStyleOption):
  """
  The cute side of Qt's QStyleOptionTabWidgetFrame: a plain Python object
  standing in front of one C++ QStyleOptionTabWidgetFrame.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionTabWidgetFrame
  is built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionTabWidgetFrame around as a copy, so every C++
  QStyleOptionTabWidgetFrame behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QStyleOptionTabWidgetFrame yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QStyleOptionTabWidgetFrame that Python can read are attributes, 8 in all:
  'lineWidth', 'midLineWidth', 'shape', 'tabBarSize',
  'rightCornerWidgetSize', 'leftCornerWidgetSize', 'tabBarRect',
  'selectedTabRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTabWidgetFrame
    &QStyleOptionTabWidgetFrame::operator=(const QStyleOptionTabWidgetFrame
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QStyleOptionTabWidgetFrame::~QStyleOptionTabWidgetFrame()': the
    destructor: Python removes its C++ QStyleOptionTabWidgetFrame by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionTabWidgetFrame is created by
    'QStyleOptionTabWidgetFrame(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionTabWidgetFrame back gives a copy the
    ritual made for Python, in a new cute QStyleOptionTabWidgetFrame.
  """

  #  The enums Qt writes inside QStyleOptionTabWidgetFrame, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionTabWidgetFrame::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](11)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionTabWidgetFrame::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionTabWidgetFrame'

  #  What C++ makes a QStyleOptionTabWidgetFrame of, unasked, where a
  #  QStyleOptionTabWidgetFrame is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QStyleOptionTabWidgetFrame is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionTabWidgetFrame()'. Naming it makes this a value
  #  class: Python owns every C++ QStyleOptionTabWidgetFrame behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QStyleOptionTabWidgetFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionTabWidgetFrame, each read and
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
    Reads Qt's data member 'int QStyleOptionTabWidgetFrame::lineWidth'.
    """
    #  reads the data member int QStyleOptionTabWidgetFrame::lineWidth
    return self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame9lineWidth',
    )

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionTabWidgetFrame::midLineWidth'.
    """
    #  reads the data member int QStyleOptionTabWidgetFrame::midLineWidth
    return self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame12midLineWidth',
    )

  @shape.GET
  def _getShape(self) -> QTabBar.Shape:
    """
    Reads Qt's data member 'QTabBar::Shape
    QStyleOptionTabWidgetFrame::shape'.
    """
    #  reads the data member QTabBar::Shape QStyleOptionTabWidgetFrame::shape
    return QTabBar.Shape(self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame5shape',
    ))

  @tabBarSize.GET
  def _getTabBarSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QStyleOptionTabWidgetFrame::tabBarSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionTabWidgetFrame. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QStyleOptionTabWidgetFrame::tabBarSize
    address = self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame10tabBarSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @rightCornerWidgetSize.GET
  def _getRightCornerWidgetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QStyleOptionTabWidgetFrame::rightCornerWidgetSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStyleOptionTabWidgetFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize
    #      QStyleOptionTabWidgetFrame::rightCornerWidgetSize
    address = self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame21rightCornerWidgetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @leftCornerWidgetSize.GET
  def _getLeftCornerWidgetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QStyleOptionTabWidgetFrame::leftCornerWidgetSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QStyleOptionTabWidgetFrame. It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      QStyleOptionTabWidgetFrame::leftCornerWidgetSize
    address = self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame20leftCornerWidgetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @tabBarRect.GET
  def _getTabBarRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QStyleOptionTabWidgetFrame::tabBarRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionTabWidgetFrame. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QStyleOptionTabWidgetFrame::tabBarRect
    address = self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame10tabBarRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @selectedTabRect.GET
  def _getSelectedTabRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QStyleOptionTabWidgetFrame::selectedTabRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QStyleOptionTabWidgetFrame. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QStyleOptionTabWidgetFrame::selectedTabRect
    address = self.uglySide.call(
        'ritual_get_26QStyleOptionTabWidgetFrame15selectedTabRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionTabWidgetFrame::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QStyleOptionTabWidgetFrame::lineWidth
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame9lineWidth', value,
    )

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionTabWidgetFrame::midLineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QStyleOptionTabWidgetFrame::midLineWidth
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame12midLineWidth', value,
    )

  @shape.SET
  def _setShape(self, value: QTabBar.Shape) -> None:
    """
    Writes Qt's data member 'QTabBar::Shape
    QStyleOptionTabWidgetFrame::shape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTabBar.Shape):
      raise TypeException('shape', value, QTabBar.Shape)
    #  writes the data member QTabBar::Shape
    #      QStyleOptionTabWidgetFrame::shape
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame5shape', value.value,
    )

  @tabBarSize.SET
  def _setTabBarSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QStyleOptionTabWidgetFrame::tabBarSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('tabBarSize', value, QSize)
    #  writes the data member QSize QStyleOptionTabWidgetFrame::tabBarSize
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame10tabBarSize',
        self._valueOf(value),
    )

  @rightCornerWidgetSize.SET
  def _setRightCornerWidgetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QStyleOptionTabWidgetFrame::rightCornerWidgetSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('rightCornerWidgetSize', value, QSize)
    #  writes the data member QSize
    #      QStyleOptionTabWidgetFrame::rightCornerWidgetSize
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame21rightCornerWidgetSize',
        self._valueOf(value),
    )

  @leftCornerWidgetSize.SET
  def _setLeftCornerWidgetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QStyleOptionTabWidgetFrame::leftCornerWidgetSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('leftCornerWidgetSize', value, QSize)
    #  writes the data member QSize
    #      QStyleOptionTabWidgetFrame::leftCornerWidgetSize
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame20leftCornerWidgetSize',
        self._valueOf(value),
    )

  @tabBarRect.SET
  def _setTabBarRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QStyleOptionTabWidgetFrame::tabBarRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('tabBarRect', value, QRect)
    #  writes the data member QRect QStyleOptionTabWidgetFrame::tabBarRect
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame10tabBarRect',
        self._valueOf(value),
    )

  @selectedTabRect.SET
  def _setSelectedTabRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QStyleOptionTabWidgetFrame::selectedTabRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('selectedTabRect', value, QRect)
    #  writes the data member QRect
    #      QStyleOptionTabWidgetFrame::selectedTabRect
    self.uglySide.call(
        'ritual_set_26QStyleOptionTabWidgetFrame15selectedTabRect',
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
    Gives a new QStyleOptionTabWidgetFrame made by Qt's copy constructor: a
    C++ QStyleOptionTabWidgetFrame of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionTabWidgetFrame(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTabWidgetFrame:
    """As '__copy__': C++ copies a QStyleOptionTabWidgetFrame whole."""
    return QStyleOptionTabWidgetFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabwidgetframe.html
    """
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QStyleOptionTabWidgetFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTabWidgetFrame) -> None:
    """
    Calls Qt's 'QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
    QStyleOptionTabWidgetFrame &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabwidgetframe.html

    Parameters
    ----------

    other : QStyleOptionTabWidgetFrame
      Passed on as a value: Qt reads the C++ QStyleOptionTabWidgetFrame,
      which stays Python's own.
    """
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
    #      QStyleOptionTabWidgetFrame &other)
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QStyleOptionTabWidgetFrameC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabwidgetframe.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int version)
    self._noteCreation(QStyleOptionTabWidgetFrame, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QStyleOptionTabWidgetFrameC1Ei', version,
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
