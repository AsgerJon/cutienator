"""
QQC2::QStyleOptionToolBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionToolBar to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2


class QStyleOptionToolBar(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionToolBar: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionToolBar.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionToolBar is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionToolBar around as a copy, so every C++
  QQC2::QStyleOptionToolBar behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionToolBar yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionToolBar that Python can read are attributes, 6 in all:
  'positionOfLine', 'positionWithinLine', 'toolBarArea', 'features',
  'lineWidth', 'midLineWidth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionToolBar &QQC2::QStyleOptionToolBar::operator=(const
    QStyleOptionToolBar &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionToolBar::~QStyleOptionToolBar()': the destructor:
    Python removes its C++ QQC2::QStyleOptionToolBar by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionToolBar is created at the first use, not by
    'QQC2::QStyleOptionToolBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionToolBar back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionToolBar.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionToolBar, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBar::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](14)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBar::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
    """

    Version = Kee[int](1)

  class ToolBarFeature(CuteFlags):
    """
    The flags enum 'QQC2::QStyleOptionToolBar::ToolBarFeature' of Qt, with
    the 2 names Qt gives in it. Qt names the type of its combinations
    'QQC2::QStyleOptionToolBar::ToolBarFeatures'.
    """

    NULL = 0x0
    Movable = 0x1

  ToolBarFeatures = ToolBarFeature

  class ToolBarPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBar::ToolBarPosition' of Qt, with the 4
    names Qt gives in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOne = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionToolBar'

  #  What C++ makes a QQC2::QStyleOptionToolBar of, unasked, where a
  #  QQC2::QStyleOptionToolBar is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionToolBar is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionToolBar()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionToolBar behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC219QStyleOptionToolBarD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionToolBar, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  positionOfLine = Field()
  positionWithinLine = Field()
  toolBarArea = Field()
  features = Field()
  lineWidth = Field()
  midLineWidth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @positionOfLine.GET
  def _getPositionOfLine(self) -> ToolBarPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarPosition
    QQC2::QStyleOptionToolBar::positionOfLine'.
    """
    #  reads the data member ToolBarPosition
    #      QQC2::QStyleOptionToolBar::positionOfLine
    return QStyleOptionToolBar.ToolBarPosition(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar14positionOfLine',
    ))

  @positionWithinLine.GET
  def _getPositionWithinLine(self) -> ToolBarPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarPosition
    QQC2::QStyleOptionToolBar::positionWithinLine'.
    """
    #  reads the data member ToolBarPosition
    #      QQC2::QStyleOptionToolBar::positionWithinLine
    return QStyleOptionToolBar.ToolBarPosition(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar18positionWithinLine',
    ))

  @toolBarArea.GET
  def _getToolBarArea(self) -> Qt.ToolBarArea:
    """
    Reads Qt's data member 'Qt::ToolBarArea
    QQC2::QStyleOptionToolBar::toolBarArea'.
    """
    #  reads the data member Qt::ToolBarArea
    #      QQC2::QStyleOptionToolBar::toolBarArea
    return Qt.ToolBarArea(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar11toolBarArea',
    ))

  @features.GET
  def _getFeatures(self) -> ToolBarFeatures:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarFeatures
    QQC2::QStyleOptionToolBar::features'.
    """
    #  reads the data member ToolBarFeatures
    #      QQC2::QStyleOptionToolBar::features
    return QStyleOptionToolBar.ToolBarFeatures(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar8features',
    ))

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionToolBar::lineWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionToolBar::lineWidth
    return self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar9lineWidth',
    )

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionToolBar::midLineWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionToolBar::midLineWidth
    return self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBar12midLineWidth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @positionOfLine.SET
  def _setPositionOfLine(self, value: ToolBarPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarPosition
    QQC2::QStyleOptionToolBar::positionOfLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarPosition):
      raise TypeException(
          'positionOfLine', value, QStyleOptionToolBar.ToolBarPosition)
    #  writes the data member ToolBarPosition
    #      QQC2::QStyleOptionToolBar::positionOfLine
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar14positionOfLine', value.value,
    )

  @positionWithinLine.SET
  def _setPositionWithinLine(self, value: ToolBarPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarPosition
    QQC2::QStyleOptionToolBar::positionWithinLine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarPosition):
      raise TypeException(
          'positionWithinLine', value, QStyleOptionToolBar.ToolBarPosition)
    #  writes the data member ToolBarPosition
    #      QQC2::QStyleOptionToolBar::positionWithinLine
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar18positionWithinLine',
        value.value,
    )

  @toolBarArea.SET
  def _setToolBarArea(self, value: Qt.ToolBarArea) -> None:
    """
    Writes Qt's data member 'Qt::ToolBarArea
    QQC2::QStyleOptionToolBar::toolBarArea'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ToolBarArea):
      raise TypeException('toolBarArea', value, Qt.ToolBarArea)
    #  writes the data member Qt::ToolBarArea
    #      QQC2::QStyleOptionToolBar::toolBarArea
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar11toolBarArea', value.value,
    )

  @features.SET
  def _setFeatures(self, value: ToolBarFeatures) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolBar::ToolBarFeatures
    QQC2::QStyleOptionToolBar::features'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarFeatures):
      raise TypeException(
          'features', value, QStyleOptionToolBar.ToolBarFeatures)
    #  writes the data member ToolBarFeatures
    #      QQC2::QStyleOptionToolBar::features
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar8features', value.value,
    )

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionToolBar::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionToolBar::lineWidth
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar9lineWidth', value,
    )

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionToolBar::midLineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionToolBar::midLineWidth
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBar12midLineWidth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionToolBar:
    """
    Gives a new QQC2::QStyleOptionToolBar made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionToolBar of its own, which Python owns, holding what
    this one holds.
    """
    return QStyleOptionToolBar(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionToolBar:
    """As '__copy__': C++ copies a QQC2::QStyleOptionToolBar whole."""
    return QStyleOptionToolBar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBar::QStyleOptionToolBar()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbar.html#QStyleOptionToolBar
    """
    #  QQC2::QStyleOptionToolBar::QStyleOptionToolBar()
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBarC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionToolBar) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBar::QStyleOptionToolBar(const QStyleOptionToolBar
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbar.html#QStyleOptionToolBar

    Parameters
    ----------

    other : QStyleOptionToolBar
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionToolBar, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionToolBar::QStyleOptionToolBar(const
    #      QStyleOptionToolBar &other)
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBarC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBar::QStyleOptionToolBar(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbar.html#QStyleOptionToolBar

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionToolBar::QStyleOptionToolBar(int version)
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBarC1Ei',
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
