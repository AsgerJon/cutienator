"""
QQC2::QStyleOption binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOption to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStyleOption(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQC2::QStyleOption: a plain Python object standing in
  front of one C++ QQC2::QStyleOption.

  C++ hands a QQC2::QStyleOption around as a copy, so every C++
  QQC2::QStyleOption behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOption yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQC2::QStyleOption that
  Python can read are attributes, 10 in all: 'version', 'type', 'state',
  'direction', 'rect', 'fontMetrics', 'palette', 'styleObject', 'control',
  'window'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QStyleOption::~QStyleOption()': the destructor: Python
    removes its C++ QQC2::QStyleOption by it, and has no other use for it.
  - Qt's 'QStyleOption &QQC2::QStyleOption::operator=(const QStyleOption
    &other)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOption is created at the first use, not by
    'QQC2::QStyleOption(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOption back gives a copy the ritual made
    for Python, in a new cute QQC2::QStyleOption.
  """

  #  The enums Qt writes inside QQC2::QStyleOption, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class OptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOption::OptionType' of Qt, with the 27 names Qt
    gives in it.
    """

    SO_Default = Kee[int](0)
    SO_FocusRect = Kee[int](1)
    SO_Button = Kee[int](2)
    SO_Tab = Kee[int](3)
    SO_MenuItem = Kee[int](4)
    SO_Frame = Kee[int](5)
    SO_ProgressBar = Kee[int](6)
    SO_ToolBox = Kee[int](7)
    SO_Header = Kee[int](8)
    SO_DockWidget = Kee[int](9)
    SO_ViewItem = Kee[int](10)
    SO_TabWidgetFrame = Kee[int](11)
    SO_TabBarBase = Kee[int](12)
    SO_RubberBand = Kee[int](13)
    SO_ToolBar = Kee[int](14)
    SO_GraphicsItem = Kee[int](15)
    SO_Complex = Kee[int](983040)
    SO_Slider = Kee[int](983041)
    SO_SpinBox = Kee[int](983042)
    SO_ToolButton = Kee[int](983043)
    SO_ComboBox = Kee[int](983044)
    SO_TitleBar = Kee[int](983045)
    SO_GroupBox = Kee[int](983046)
    SO_SizeGrip = Kee[int](983047)
    SO_SearchField = Kee[int](983048)
    SO_CustomBase = Kee[int](3840)
    SO_ComplexCustomBase = Kee[int](251658240)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOption::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](0)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOption::StyleOptionVersion' of Qt, with the 1 names
    Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOption'

  #  What C++ makes a QQC2::QStyleOption of, unasked, where a
  #  QQC2::QStyleOption is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOption is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOption()'. Naming it makes this a value class: Python
  #  owns every C++ QQC2::QStyleOption behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC212QStyleOptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOption, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  version = Field()
  type = Field()
  state = Field()
  direction = Field()
  rect = Field()
  fontMetrics = Field()
  palette = Field()
  styleObject = Field()
  control = Field()
  window = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOption::version'.
    """
    #  reads the data member int QQC2::QStyleOption::version
    return self.uglySide.call('ritual_get_4QQC212QStyleOption7version')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOption::type'.
    """
    #  reads the data member int QQC2::QStyleOption::type
    return self.uglySide.call('ritual_get_4QQC212QStyleOption4type')

  @state.GET
  def _getState(self) -> QQC2.QStyle.State:
    """
    Reads Qt's data member 'QQC2::QStyle::State QQC2::QStyleOption::state'.
    """
    #  reads the data member QStyle::State QQC2::QStyleOption::state
    return QQC2.QStyle.State(self.uglySide.call(
        'ritual_get_4QQC212QStyleOption5state',
    ))

  @direction.GET
  def _getDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQC2::QStyleOption::direction'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQC2::QStyleOption::direction
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_4QQC212QStyleOption9direction',
    ))

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QStyleOption::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQC2::QStyleOption. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QQC2::QStyleOption::rect
    address = self.uglySide.call('ritual_get_4QQC212QStyleOption4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @fontMetrics.GET
  def _getFontMetrics(self) -> QFontMetrics:
    """
    Reads Qt's data member 'QFontMetrics QQC2::QStyleOption::fontMetrics' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOption. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFontMetrics QQC2::QStyleOption::fontMetrics
    address = self.uglySide.call(
        'ritual_get_4QQC212QStyleOption11fontMetrics',
    )
    from ..QtGui import QFontMetrics
    return QFontMetrics._cuteInside(address, self)

  @palette.GET
  def _getPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QQC2::QStyleOption::palette' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOption. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPalette QQC2::QStyleOption::palette
    address = self.uglySide.call('ritual_get_4QQC212QStyleOption7palette')
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @styleObject.GET
  def _getStyleObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQC2::QStyleOption::styleObject'.
    """
    #  reads the data member QObject * QQC2::QStyleOption::styleObject
    address = self.uglySide.call(
        'ritual_get_4QQC212QStyleOption11styleObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @control.GET
  def _getControl(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQC2::QStyleOption::control'.
    """
    #  reads the data member QQuickItem * QQC2::QStyleOption::control
    address = self.uglySide.call('ritual_get_4QQC212QStyleOption7control')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QQC2::QStyleOption::window'.
    """
    #  reads the data member QWindow * QQC2::QStyleOption::window
    address = self.uglySide.call('ritual_get_4QQC212QStyleOption6window')
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOption::version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int QQC2::QStyleOption::version
    self.uglySide.call('ritual_set_4QQC212QStyleOption7version', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOption::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int QQC2::QStyleOption::type
    self.uglySide.call('ritual_set_4QQC212QStyleOption4type', value)

  @state.SET
  def _setState(self, value: QQC2.QStyle.State) -> None:
    """
    Writes Qt's data member 'QQC2::QStyle::State QQC2::QStyleOption::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQC2.QStyle.State):
      raise TypeException('state', value, QQC2.QStyle.State)
    #  writes the data member QStyle::State QQC2::QStyleOption::state
    self.uglySide.call('ritual_set_4QQC212QStyleOption5state', value.value)

  @direction.SET
  def _setDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQC2::QStyleOption::direction'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('direction', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQC2::QStyleOption::direction
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption9direction', value.value,
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QStyleOption::rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QQC2::QStyleOption::rect
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption4rect', self._valueOf(value),
    )

  @fontMetrics.SET
  def _setFontMetrics(self, value: QFontMetrics) -> None:
    """
    Writes Qt's data member 'QFontMetrics QQC2::QStyleOption::fontMetrics'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFontMetrics
    if not isinstance(value, QFontMetrics):
      raise TypeException('fontMetrics', value, QFontMetrics)
    #  writes the data member QFontMetrics QQC2::QStyleOption::fontMetrics
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption11fontMetrics', self._valueOf(value),
    )

  @palette.SET
  def _setPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QQC2::QStyleOption::palette'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('palette', value, QPalette)
    #  writes the data member QPalette QQC2::QStyleOption::palette
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption7palette', self._valueOf(value),
    )

  @styleObject.SET
  def _setStyleObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQC2::QStyleOption::styleObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('styleObject', value, QObject, NoneType)
    #  writes the data member QObject * QQC2::QStyleOption::styleObject
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption11styleObject',
        self._addressOf(value, 'QObject'),
    )

  @control.SET
  def _setControl(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQC2::QStyleOption::control'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('control', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQC2::QStyleOption::control
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption7control', self._addressOf(value),
    )

  @window.SET
  def _setWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QQC2::QStyleOption::window'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('window', value, QWindow, NoneType)
    #  writes the data member QWindow * QQC2::QStyleOption::window
    self.uglySide.call(
        'ritual_set_4QQC212QStyleOption6window', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOption:
    """
    Gives a new QQC2::QStyleOption made by Qt's copy constructor: a C++
    QQC2::QStyleOption of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOption(self)

  def __deepcopy__(self, memo: dict) -> QStyleOption:
    """As '__copy__': C++ copies a QQC2::QStyleOption whole."""
    return QStyleOption(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(self, version: int = 1, type: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QQC2::QStyleOption::QStyleOption(int
    version, int type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoption.html#QStyleOption

    Parameters
    ----------

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QQC2::QStyleOption::QStyleOption(int version, int type)
    self._noteCreation(QStyleOption, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC212QStyleOptionC1Eii',
        version, type,
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOption) -> None:
    """
    Notes what was given, for Qt's 'QQC2::QStyleOption::QStyleOption(const
    QStyleOption &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoption.html#QStyleOption

    Parameters
    ----------

    other : QStyleOption
      Passed on as a value: Qt reads the C++ QQC2::QStyleOption, which stays
      Python's own.
    """
    #  QQC2::QStyleOption::QStyleOption(const QStyleOption &other)
    self._noteCreation(QStyleOption, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC212QStyleOptionC1ERKS0_',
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
