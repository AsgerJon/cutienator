"""
QStyleOptionTab binding of the Qt C++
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
from . import QStyleOption, QTabBar


class QStyleOptionTab(QStyleOption):
  """
  The cute side of Qt's QStyleOptionTab: a plain Python object standing in
  front of one C++ QStyleOptionTab.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionTab is built on
  Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionTab around as a copy, so every C++ QStyleOptionTab
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionTab yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QStyleOptionTab that Python
  can read are attributes, 13 in all: 'shape', 'text', 'icon', 'row',
  'position', 'selectedPosition', 'cornerWidgets', 'iconSize',
  'documentMode', 'leftButtonSize', 'rightButtonSize', 'features',
  'tabIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTab &QStyleOptionTab::operator=(const QStyleOptionTab
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QStyleOptionTab::~QStyleOptionTab()': the destructor: Python
    removes its C++ QStyleOptionTab by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionTab is created by 'QStyleOptionTab(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionTab back gives a copy the ritual made for
    Python, in a new cute QStyleOptionTab.
  """

  #  The enums Qt writes inside QStyleOptionTab, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class CornerWidget(CuteFlags):
    """
    The flags enum 'QStyleOptionTab::CornerWidget' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QStyleOptionTab::CornerWidgets'.
    """

    NoCornerWidgets = 0x0
    LeftCornerWidget = 0x1
    RightCornerWidget = 0x2

  CornerWidgets = CornerWidget

  class SelectedPosition(CuteNum):
    """
    The enum 'QStyleOptionTab::SelectedPosition' of Qt, with the 3 names Qt
    gives in it.
    """

    NotAdjacent = Kee[int](0)
    NextIsSelected = Kee[int](1)
    PreviousIsSelected = Kee[int](2)

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionTab::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](3)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionTab::StyleOptionVersion' of Qt, with the 1 names Qt
    gives in it.
    """

    Version = Kee[int](1)

  class TabFeature(CuteFlags):
    """
    The flags enum 'QStyleOptionTab::TabFeature' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QStyleOptionTab::TabFeatures'.
    """

    NULL = 0x0
    HasFrame = 0x1
    MinimumSizeHint = 0x2

  TabFeatures = TabFeature

  class TabPosition(CuteNum):
    """
    The enum 'QStyleOptionTab::TabPosition' of Qt, with the 5 names Qt gives
    in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOneTab = Kee[int](3)
    Moving = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionTab'

  #  What C++ makes a QStyleOptionTab of, unasked, where a QStyleOptionTab is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QStyleOptionTab is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionTab()'. Naming it makes this a value class: Python
  #  owns every C++ QStyleOptionTab behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QStyleOptionTabD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionTab, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  shape = Field()
  text = Field()
  icon = Field()
  row = Field()
  position = Field()
  selectedPosition = Field()
  cornerWidgets = Field()
  iconSize = Field()
  documentMode = Field()
  leftButtonSize = Field()
  rightButtonSize = Field()
  features = Field()
  tabIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.GET
  def _getShape(self) -> QTabBar.Shape:
    """
    Reads Qt's data member 'QTabBar::Shape QStyleOptionTab::shape'.
    """
    #  reads the data member QTabBar::Shape QStyleOptionTab::shape
    return QTabBar.Shape(self.uglySide.call(
        'ritual_get_15QStyleOptionTab5shape',
    ))

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionTab::text'.
    """
    #  reads the data member QString QStyleOptionTab::text
    return self.uglySide.call('ritual_get_15QStyleOptionTab4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QStyleOptionTab::icon' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStyleOptionTab. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QStyleOptionTab::icon
    address = self.uglySide.call('ritual_get_15QStyleOptionTab4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @row.GET
  def _getRow(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionTab::row'.
    """
    #  reads the data member int QStyleOptionTab::row
    return self.uglySide.call('ritual_get_15QStyleOptionTab3row')

  @position.GET
  def _getPosition(self) -> TabPosition:
    """
    Reads Qt's data member 'QStyleOptionTab::TabPosition
    QStyleOptionTab::position'.
    """
    #  reads the data member TabPosition QStyleOptionTab::position
    return QStyleOptionTab.TabPosition(self.uglySide.call(
        'ritual_get_15QStyleOptionTab8position',
    ))

  @selectedPosition.GET
  def _getSelectedPosition(self) -> SelectedPosition:
    """
    Reads Qt's data member 'QStyleOptionTab::SelectedPosition
    QStyleOptionTab::selectedPosition'.
    """
    #  reads the data member SelectedPosition
    #      QStyleOptionTab::selectedPosition
    return QStyleOptionTab.SelectedPosition(self.uglySide.call(
        'ritual_get_15QStyleOptionTab16selectedPosition',
    ))

  @cornerWidgets.GET
  def _getCornerWidgets(self) -> CornerWidgets:
    """
    Reads Qt's data member 'QStyleOptionTab::CornerWidgets
    QStyleOptionTab::cornerWidgets'.
    """
    #  reads the data member CornerWidgets QStyleOptionTab::cornerWidgets
    return QStyleOptionTab.CornerWidgets(self.uglySide.call(
        'ritual_get_15QStyleOptionTab13cornerWidgets',
    ))

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QStyleOptionTab::iconSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionTab. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QStyleOptionTab::iconSize
    address = self.uglySide.call('ritual_get_15QStyleOptionTab8iconSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionTab::documentMode'.
    """
    #  reads the data member bool QStyleOptionTab::documentMode
    return self.uglySide.call('ritual_get_15QStyleOptionTab12documentMode')

  @leftButtonSize.GET
  def _getLeftButtonSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QStyleOptionTab::leftButtonSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOptionTab. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QStyleOptionTab::leftButtonSize
    address = self.uglySide.call(
        'ritual_get_15QStyleOptionTab14leftButtonSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @rightButtonSize.GET
  def _getRightButtonSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QStyleOptionTab::rightButtonSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOptionTab. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QStyleOptionTab::rightButtonSize
    address = self.uglySide.call(
        'ritual_get_15QStyleOptionTab15rightButtonSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @features.GET
  def _getFeatures(self) -> TabFeatures:
    """
    Reads Qt's data member 'QStyleOptionTab::TabFeatures
    QStyleOptionTab::features'.
    """
    #  reads the data member TabFeatures QStyleOptionTab::features
    return QStyleOptionTab.TabFeatures(self.uglySide.call(
        'ritual_get_15QStyleOptionTab8features',
    ))

  @tabIndex.GET
  def _getTabIndex(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionTab::tabIndex'.
    """
    #  reads the data member int QStyleOptionTab::tabIndex
    return self.uglySide.call('ritual_get_15QStyleOptionTab8tabIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.SET
  def _setShape(self, value: QTabBar.Shape) -> None:
    """
    Writes Qt's data member 'QTabBar::Shape QStyleOptionTab::shape'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTabBar.Shape):
      raise TypeException('shape', value, QTabBar.Shape)
    #  writes the data member QTabBar::Shape QStyleOptionTab::shape
    self.uglySide.call('ritual_set_15QStyleOptionTab5shape', value.value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionTab::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionTab::text
    self.uglySide.call('ritual_set_15QStyleOptionTab4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QStyleOptionTab::icon'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QStyleOptionTab::icon
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab4icon', self._valueOf(value),
    )

  @row.SET
  def _setRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionTab::row'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('row', value, int)
    #  writes the data member int QStyleOptionTab::row
    self.uglySide.call('ritual_set_15QStyleOptionTab3row', value)

  @position.SET
  def _setPosition(self, value: TabPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionTab::TabPosition
    QStyleOptionTab::position'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.TabPosition):
      raise TypeException('position', value, QStyleOptionTab.TabPosition)
    #  writes the data member TabPosition QStyleOptionTab::position
    self.uglySide.call('ritual_set_15QStyleOptionTab8position', value.value)

  @selectedPosition.SET
  def _setSelectedPosition(self, value: SelectedPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionTab::SelectedPosition
    QStyleOptionTab::selectedPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.SelectedPosition):
      raise TypeException(
          'selectedPosition', value, QStyleOptionTab.SelectedPosition)
    #  writes the data member SelectedPosition
    #      QStyleOptionTab::selectedPosition
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab16selectedPosition', value.value,
    )

  @cornerWidgets.SET
  def _setCornerWidgets(self, value: CornerWidgets) -> None:
    """
    Writes Qt's data member 'QStyleOptionTab::CornerWidgets
    QStyleOptionTab::cornerWidgets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.CornerWidgets):
      raise TypeException(
          'cornerWidgets', value, QStyleOptionTab.CornerWidgets)
    #  writes the data member CornerWidgets QStyleOptionTab::cornerWidgets
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab13cornerWidgets', value.value,
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QStyleOptionTab::iconSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QStyleOptionTab::iconSize
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab8iconSize', self._valueOf(value),
    )

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionTab::documentMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QStyleOptionTab::documentMode
    self.uglySide.call('ritual_set_15QStyleOptionTab12documentMode', value)

  @leftButtonSize.SET
  def _setLeftButtonSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QStyleOptionTab::leftButtonSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('leftButtonSize', value, QSize)
    #  writes the data member QSize QStyleOptionTab::leftButtonSize
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab14leftButtonSize', self._valueOf(value),
    )

  @rightButtonSize.SET
  def _setRightButtonSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QStyleOptionTab::rightButtonSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('rightButtonSize', value, QSize)
    #  writes the data member QSize QStyleOptionTab::rightButtonSize
    self.uglySide.call(
        'ritual_set_15QStyleOptionTab15rightButtonSize',
        self._valueOf(value),
    )

  @features.SET
  def _setFeatures(self, value: TabFeatures) -> None:
    """
    Writes Qt's data member 'QStyleOptionTab::TabFeatures
    QStyleOptionTab::features'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.TabFeatures):
      raise TypeException('features', value, QStyleOptionTab.TabFeatures)
    #  writes the data member TabFeatures QStyleOptionTab::features
    self.uglySide.call('ritual_set_15QStyleOptionTab8features', value.value)

  @tabIndex.SET
  def _setTabIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionTab::tabIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabIndex', value, int)
    #  writes the data member int QStyleOptionTab::tabIndex
    self.uglySide.call('ritual_set_15QStyleOptionTab8tabIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTab:
    """
    Gives a new QStyleOptionTab made by Qt's copy constructor: a C++
    QStyleOptionTab of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionTab(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTab:
    """As '__copy__': C++ copies a QStyleOptionTab whole."""
    return QStyleOptionTab(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStyleOptionTab::QStyleOptionTab()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontab.html#QStyleOptionTab
    """
    #  QStyleOptionTab::QStyleOptionTab()
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QStyleOptionTabC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTab) -> None:
    """
    Calls Qt's 'QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontab.html#QStyleOptionTab

    Parameters
    ----------

    other : QStyleOptionTab
      Passed on as a value: Qt reads the C++ QStyleOptionTab, which stays
      Python's own.
    """
    #  QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QStyleOptionTabC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's 'QStyleOptionTab::QStyleOptionTab(int
    version)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontab.html#QStyleOptionTab

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionTab::QStyleOptionTab(int version)
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QStyleOptionTabC1Ei', version,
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
