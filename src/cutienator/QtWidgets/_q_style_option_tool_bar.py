"""
QStyleOptionToolBar binding of the Qt C++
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

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QStyleOption


class QStyleOptionToolBar(QStyleOption):
  """
  The cute side of Qt's QStyleOptionToolBar: a plain Python object standing
  in front of one C++ QStyleOptionToolBar.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionToolBar is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionToolBar around as a copy, so every C++
  QStyleOptionToolBar behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionToolBar yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QStyleOptionToolBar that
  Python can read are attributes, 6 in all: 'positionOfLine',
  'positionWithinLine', 'toolBarArea', 'features', 'lineWidth',
  'midLineWidth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionToolBar &QStyleOptionToolBar::operator=(const
    QStyleOptionToolBar &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionToolBar::~QStyleOptionToolBar()': the destructor:
    Python removes its C++ QStyleOptionToolBar by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionToolBar is created by 'QStyleOptionToolBar(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionToolBar back gives a copy the ritual made
    for Python, in a new cute QStyleOptionToolBar.
  """

  #  The enums Qt writes inside QStyleOptionToolBar, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionToolBar::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](14)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionToolBar::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  class ToolBarFeature(CuteFlags):
    """
    The flags enum 'QStyleOptionToolBar::ToolBarFeature' of Qt, with the 2
    names Qt gives in it. Qt names the type of its combinations
    'QStyleOptionToolBar::ToolBarFeatures'.
    """

    NULL = 0x0
    Movable = 0x1

  ToolBarFeatures = ToolBarFeature

  class ToolBarPosition(CuteNum):
    """
    The enum 'QStyleOptionToolBar::ToolBarPosition' of Qt, with the 4 names
    Qt gives in it.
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
  __qt_class__ = 'QStyleOptionToolBar'

  #  What C++ makes a QStyleOptionToolBar of, unasked, where a
  #  QStyleOptionToolBar is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionToolBar is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionToolBar()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionToolBar behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QStyleOptionToolBarD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionToolBar, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
    Reads Qt's data member 'QStyleOptionToolBar::ToolBarPosition
    QStyleOptionToolBar::positionOfLine'.
    """
    #  reads the data member ToolBarPosition
    #      QStyleOptionToolBar::positionOfLine
    return QStyleOptionToolBar.ToolBarPosition(self.uglySide.call(
        'ritual_get_19QStyleOptionToolBar14positionOfLine',
    ))

  @positionWithinLine.GET
  def _getPositionWithinLine(self) -> ToolBarPosition:
    """
    Reads Qt's data member 'QStyleOptionToolBar::ToolBarPosition
    QStyleOptionToolBar::positionWithinLine'.
    """
    #  reads the data member ToolBarPosition
    #      QStyleOptionToolBar::positionWithinLine
    return QStyleOptionToolBar.ToolBarPosition(self.uglySide.call(
        'ritual_get_19QStyleOptionToolBar18positionWithinLine',
    ))

  @toolBarArea.GET
  def _getToolBarArea(self) -> Qt.ToolBarArea:
    """
    Reads Qt's data member 'Qt::ToolBarArea
    QStyleOptionToolBar::toolBarArea'.
    """
    #  reads the data member Qt::ToolBarArea QStyleOptionToolBar::toolBarArea
    return Qt.ToolBarArea(self.uglySide.call(
        'ritual_get_19QStyleOptionToolBar11toolBarArea',
    ))

  @features.GET
  def _getFeatures(self) -> ToolBarFeatures:
    """
    Reads Qt's data member 'QStyleOptionToolBar::ToolBarFeatures
    QStyleOptionToolBar::features'.
    """
    #  reads the data member ToolBarFeatures QStyleOptionToolBar::features
    return QStyleOptionToolBar.ToolBarFeatures(self.uglySide.call(
        'ritual_get_19QStyleOptionToolBar8features',
    ))

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionToolBar::lineWidth'.
    """
    #  reads the data member int QStyleOptionToolBar::lineWidth
    return self.uglySide.call('ritual_get_19QStyleOptionToolBar9lineWidth')

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionToolBar::midLineWidth'.
    """
    #  reads the data member int QStyleOptionToolBar::midLineWidth
    return self.uglySide.call(
        'ritual_get_19QStyleOptionToolBar12midLineWidth',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @positionOfLine.SET
  def _setPositionOfLine(self, value: ToolBarPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionToolBar::ToolBarPosition
    QStyleOptionToolBar::positionOfLine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarPosition):
      raise TypeException(
          'positionOfLine', value, QStyleOptionToolBar.ToolBarPosition)
    #  writes the data member ToolBarPosition
    #      QStyleOptionToolBar::positionOfLine
    self.uglySide.call(
        'ritual_set_19QStyleOptionToolBar14positionOfLine', value.value,
    )

  @positionWithinLine.SET
  def _setPositionWithinLine(self, value: ToolBarPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionToolBar::ToolBarPosition
    QStyleOptionToolBar::positionWithinLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarPosition):
      raise TypeException(
          'positionWithinLine', value, QStyleOptionToolBar.ToolBarPosition)
    #  writes the data member ToolBarPosition
    #      QStyleOptionToolBar::positionWithinLine
    self.uglySide.call(
        'ritual_set_19QStyleOptionToolBar18positionWithinLine', value.value,
    )

  @toolBarArea.SET
  def _setToolBarArea(self, value: Qt.ToolBarArea) -> None:
    """
    Writes Qt's data member 'Qt::ToolBarArea
    QStyleOptionToolBar::toolBarArea'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ToolBarArea):
      raise TypeException('toolBarArea', value, Qt.ToolBarArea)
    #  writes the data member Qt::ToolBarArea
    #      QStyleOptionToolBar::toolBarArea
    self.uglySide.call(
        'ritual_set_19QStyleOptionToolBar11toolBarArea', value.value,
    )

  @features.SET
  def _setFeatures(self, value: ToolBarFeatures) -> None:
    """
    Writes Qt's data member 'QStyleOptionToolBar::ToolBarFeatures
    QStyleOptionToolBar::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBar.ToolBarFeatures):
      raise TypeException(
          'features', value, QStyleOptionToolBar.ToolBarFeatures)
    #  writes the data member ToolBarFeatures QStyleOptionToolBar::features
    self.uglySide.call(
        'ritual_set_19QStyleOptionToolBar8features', value.value,
    )

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionToolBar::lineWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member int QStyleOptionToolBar::lineWidth
    self.uglySide.call('ritual_set_19QStyleOptionToolBar9lineWidth', value)

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionToolBar::midLineWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member int QStyleOptionToolBar::midLineWidth
    self.uglySide.call(
        'ritual_set_19QStyleOptionToolBar12midLineWidth', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionToolBar:
    """
    Gives a new QStyleOptionToolBar made by Qt's copy constructor: a C++
    QStyleOptionToolBar of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionToolBar(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionToolBar:
    """As '__copy__': C++ copies a QStyleOptionToolBar whole."""
    return QStyleOptionToolBar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionToolBar::QStyleOptionToolBar()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontoolbar.html#QStyleOptionToolBar
    """
    #  QStyleOptionToolBar::QStyleOptionToolBar()
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionToolBarC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionToolBar) -> None:
    """
    Calls Qt's 'QStyleOptionToolBar::QStyleOptionToolBar(const
    QStyleOptionToolBar &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontoolbar.html#QStyleOptionToolBar

    Parameters
    ----------

    other : QStyleOptionToolBar
      Passed on as a value: Qt reads the C++ QStyleOptionToolBar, which stays
      Python's own.
    """
    #  QStyleOptionToolBar::QStyleOptionToolBar(const QStyleOptionToolBar
    #      &other)
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionToolBarC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionToolBar::QStyleOptionToolBar(int version)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontoolbar.html#QStyleOptionToolBar

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionToolBar::QStyleOptionToolBar(int version)
    self._noteCreation(QStyleOptionToolBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionToolBarC1Ei', version,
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
