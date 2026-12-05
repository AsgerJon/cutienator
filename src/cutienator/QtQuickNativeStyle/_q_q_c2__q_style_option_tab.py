"""
QQC2::QStyleOptionTab binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionTab to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from . import QQC2


class QStyleOptionTab(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionTab: a plain Python object standing
  in front of one C++ QQC2::QStyleOptionTab.

  It is built on the cute 'QQC2::QStyleOption', as Qt's QQC2::QStyleOptionTab
  is built on Qt's QQC2::QStyleOption, and has everything that class has.

  C++ hands a QQC2::QStyleOptionTab around as a copy, so every C++
  QQC2::QStyleOptionTab behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionTab yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QQC2::QStyleOptionTab
  that Python can read are attributes, 12 in all: 'text', 'icon', 'row',
  'position', 'shape', 'selectedPosition', 'cornerWidgets', 'iconSize',
  'documentMode', 'leftButtonSize', 'rightButtonSize', 'features'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTab &QQC2::QStyleOptionTab::operator=(const
    QStyleOptionTab &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionTab::~QStyleOptionTab()': the destructor: Python
    removes its C++ QQC2::QStyleOptionTab by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionTab is created at the first use, not by
    'QQC2::QStyleOptionTab(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionTab back gives a copy the ritual
    made for Python, in a new cute QQC2::QStyleOptionTab.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionTab, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CornerWidget(CuteFlags):
    """
    The flags enum 'QQC2::QStyleOptionTab::CornerWidget' of Qt, with the 3
    names Qt gives in it. Qt names the type of its combinations
    'QQC2::QStyleOptionTab::CornerWidgets'.
    """

    NoCornerWidgets = 0x0
    LeftCornerWidget = 0x1
    RightCornerWidget = 0x2

  CornerWidgets = CornerWidget

  class SelectedPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTab::SelectedPosition' of Qt, with the 3
    names Qt gives in it.
    """

    NotAdjacent = Kee[int](0)
    NextIsSelected = Kee[int](1)
    PreviousIsSelected = Kee[int](2)

  class Shape(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTab::Shape' of Qt, with the 8 names Qt gives
    in it.
    """

    RoundedNorth = Kee[int](0)
    RoundedSouth = Kee[int](1)
    RoundedWest = Kee[int](2)
    RoundedEast = Kee[int](3)
    TriangularNorth = Kee[int](4)
    TriangularSouth = Kee[int](5)
    TriangularWest = Kee[int](6)
    TriangularEast = Kee[int](7)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTab::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](3)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTab::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](3)

  class TabFeature(CuteFlags):
    """
    The flags enum 'QQC2::QStyleOptionTab::TabFeature' of Qt, with the 2
    names Qt gives in it. Qt names the type of its combinations
    'QQC2::QStyleOptionTab::TabFeatures'.
    """

    NULL = 0x0
    HasFrame = 0x1

  TabFeatures = TabFeature

  class TabPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTab::TabPosition' of Qt, with the 4 names Qt
    gives in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOneTab = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionTab'

  #  What C++ makes a QQC2::QStyleOptionTab of, unasked, where a
  #  QQC2::QStyleOptionTab is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionTab is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionTab()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionTab behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC215QStyleOptionTabD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionTab, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  text = Field()
  icon = Field()
  row = Field()
  position = Field()
  shape = Field()
  selectedPosition = Field()
  cornerWidgets = Field()
  iconSize = Field()
  documentMode = Field()
  leftButtonSize = Field()
  rightButtonSize = Field()
  features = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionTab::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionTab::text
    return self.uglySide.call('ritual_get_4QQC215QStyleOptionTab4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionTab::icon' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionTab. It keeps this object alive while it
    is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionTab::icon
    address = self.uglySide.call('ritual_get_4QQC215QStyleOptionTab4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @row.GET
  def _getRow(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionTab::row'.
    """
    #  reads the data member int QQC2::QStyleOptionTab::row
    return self.uglySide.call('ritual_get_4QQC215QStyleOptionTab3row')

  @position.GET
  def _getPosition(self) -> TabPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::TabPosition
    QQC2::QStyleOptionTab::position'.
    """
    #  reads the data member TabPosition QQC2::QStyleOptionTab::position
    return QStyleOptionTab.TabPosition(self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab8position',
    ))

  @shape.GET
  def _getShape(self) -> Shape:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTab::shape'.
    """
    #  reads the data member Shape QQC2::QStyleOptionTab::shape
    return QStyleOptionTab.Shape(self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab5shape',
    ))

  @selectedPosition.GET
  def _getSelectedPosition(self) -> SelectedPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::SelectedPosition
    QQC2::QStyleOptionTab::selectedPosition'.
    """
    #  reads the data member SelectedPosition
    #      QQC2::QStyleOptionTab::selectedPosition
    return QStyleOptionTab.SelectedPosition(self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab16selectedPosition',
    ))

  @cornerWidgets.GET
  def _getCornerWidgets(self) -> CornerWidgets:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::CornerWidgets
    QQC2::QStyleOptionTab::cornerWidgets'.
    """
    #  reads the data member CornerWidgets
    #      QQC2::QStyleOptionTab::cornerWidgets
    return QStyleOptionTab.CornerWidgets(self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab13cornerWidgets',
    ))

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionTab::iconSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionTab. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionTab::iconSize
    address = self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionTab::documentMode'.
    """
    #  reads the data member bool QQC2::QStyleOptionTab::documentMode
    return self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab12documentMode',
    )

  @leftButtonSize.GET
  def _getLeftButtonSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionTab::leftButtonSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionTab. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionTab::leftButtonSize
    address = self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab14leftButtonSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @rightButtonSize.GET
  def _getRightButtonSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionTab::rightButtonSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionTab. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionTab::rightButtonSize
    address = self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab15rightButtonSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @features.GET
  def _getFeatures(self) -> TabFeatures:
    """
    Reads Qt's data member 'QQC2::QStyleOptionTab::TabFeatures
    QQC2::QStyleOptionTab::features'.
    """
    #  reads the data member TabFeatures QQC2::QStyleOptionTab::features
    return QStyleOptionTab.TabFeatures(self.uglySide.call(
        'ritual_get_4QQC215QStyleOptionTab8features',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionTab::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionTab::text
    self.uglySide.call('ritual_set_4QQC215QStyleOptionTab4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionTab::icon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionTab::icon
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab4icon', self._valueOf(value),
    )

  @row.SET
  def _setRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionTab::row'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('row', value, int)
    #  writes the data member int QQC2::QStyleOptionTab::row
    self.uglySide.call('ritual_set_4QQC215QStyleOptionTab3row', value)

  @position.SET
  def _setPosition(self, value: TabPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::TabPosition
    QQC2::QStyleOptionTab::position'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.TabPosition):
      raise TypeException('position', value, QStyleOptionTab.TabPosition)
    #  writes the data member TabPosition QQC2::QStyleOptionTab::position
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab8position', value.value,
    )

  @shape.SET
  def _setShape(self, value: Shape) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::Shape
    QQC2::QStyleOptionTab::shape'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.Shape):
      raise TypeException('shape', value, QStyleOptionTab.Shape)
    #  writes the data member Shape QQC2::QStyleOptionTab::shape
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab5shape', value.value,
    )

  @selectedPosition.SET
  def _setSelectedPosition(self, value: SelectedPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::SelectedPosition
    QQC2::QStyleOptionTab::selectedPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.SelectedPosition):
      raise TypeException(
          'selectedPosition', value, QStyleOptionTab.SelectedPosition)
    #  writes the data member SelectedPosition
    #      QQC2::QStyleOptionTab::selectedPosition
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab16selectedPosition', value.value,
    )

  @cornerWidgets.SET
  def _setCornerWidgets(self, value: CornerWidgets) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::CornerWidgets
    QQC2::QStyleOptionTab::cornerWidgets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.CornerWidgets):
      raise TypeException(
          'cornerWidgets', value, QStyleOptionTab.CornerWidgets)
    #  writes the data member CornerWidgets
    #      QQC2::QStyleOptionTab::cornerWidgets
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab13cornerWidgets', value.value,
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionTab::iconSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionTab::iconSize
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab8iconSize', self._valueOf(value),
    )

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionTab::documentMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QQC2::QStyleOptionTab::documentMode
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab12documentMode', value,
    )

  @leftButtonSize.SET
  def _setLeftButtonSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionTab::leftButtonSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('leftButtonSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionTab::leftButtonSize
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab14leftButtonSize',
        self._valueOf(value),
    )

  @rightButtonSize.SET
  def _setRightButtonSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionTab::rightButtonSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('rightButtonSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionTab::rightButtonSize
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab15rightButtonSize',
        self._valueOf(value),
    )

  @features.SET
  def _setFeatures(self, value: TabFeatures) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionTab::TabFeatures
    QQC2::QStyleOptionTab::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionTab.TabFeatures):
      raise TypeException('features', value, QStyleOptionTab.TabFeatures)
    #  writes the data member TabFeatures QQC2::QStyleOptionTab::features
    self.uglySide.call(
        'ritual_set_4QQC215QStyleOptionTab8features', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTab:
    """
    Gives a new QQC2::QStyleOptionTab made by Qt's copy constructor: a C++
    QQC2::QStyleOptionTab of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionTab(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTab:
    """As '__copy__': C++ copies a QQC2::QStyleOptionTab whole."""
    return QStyleOptionTab(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTab::QStyleOptionTab()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontab.html#QStyleOptionTab
    """
    #  QQC2::QStyleOptionTab::QStyleOptionTab()
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC215QStyleOptionTabC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTab) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontab.html#QStyleOptionTab

    Parameters
    ----------

    other : QStyleOptionTab
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionTab, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC215QStyleOptionTabC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTab::QStyleOptionTab(int version)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontab.html#QStyleOptionTab

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionTab::QStyleOptionTab(int version)
    self._noteCreation(QStyleOptionTab, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC215QStyleOptionTabC1Ei', version,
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
