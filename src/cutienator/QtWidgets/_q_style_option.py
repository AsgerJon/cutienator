"""
QStyleOption binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteAnew', '__option_classes__', '__second_versions__', written by hand
#  on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStyleOption(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStyleOption: a plain Python object standing in front
  of one C++ QStyleOption.

  C++ hands a QStyleOption around as a copy, so every C++ QStyleOption behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStyleOption that has a ritual and that Python can
  call so far, 1 name in all: 'initFrom'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QStyleOption that Python can
  read are attributes, 8 in all: 'version', 'type', 'state', 'direction',
  'rect', 'fontMetrics', 'palette', 'styleObject'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOption::~QStyleOption()': the destructor: Python removes its
    C++ QStyleOption by it, and has no other use for it.
  - Qt's 'QStyleOption &QStyleOption::operator=(const QStyleOption &other)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QStyleOption is created by 'QStyleOption(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QStyleOption back gives a copy the ritual made for
    Python, in a new cute QStyleOption.
  """

  #  The enums Qt writes inside QStyleOption, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class OptionType(CuteNum):
    """
    The enum 'QStyleOption::OptionType' of Qt, with the 26 names Qt gives in
    it.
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
    SO_CustomBase = Kee[int](3840)
    SO_ComplexCustomBase = Kee[int](251658240)

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOption::StyleOptionType' of Qt, with the 1 names Qt gives
    in it.
    """

    Type = Kee[int](0)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOption::StyleOptionVersion' of Qt, with the 1 names Qt
    gives in it.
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
  __qt_class__ = 'QStyleOption'

  #  What C++ makes a QStyleOption of, unasked, where a QStyleOption is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QStyleOption is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOption()'. Naming it makes this a value class: Python owns
  #  every C++ QStyleOption behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QStyleOptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOption, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  version = Field()
  type = Field()
  state = Field()
  direction = Field()
  rect = Field()
  fontMetrics = Field()
  palette = Field()
  styleObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'int QStyleOption::version'.
    """
    #  reads the data member int QStyleOption::version
    return self.uglySide.call('ritual_get_12QStyleOption7version')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int QStyleOption::type'.
    """
    #  reads the data member int QStyleOption::type
    return self.uglySide.call('ritual_get_12QStyleOption4type')

  @state.GET
  def _getState(self) -> QStyle.State:
    """
    Reads Qt's data member 'QStyle::State QStyleOption::state'.
    """
    #  reads the data member QStyle::State QStyleOption::state
    return QStyle.State(self.uglySide.call(
        'ritual_get_12QStyleOption5state',
    ))

  @direction.GET
  def _getDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection QStyleOption::direction'.
    """
    #  reads the data member Qt::LayoutDirection QStyleOption::direction
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_12QStyleOption9direction',
    ))

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QStyleOption::rect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QStyleOption. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QStyleOption::rect
    address = self.uglySide.call('ritual_get_12QStyleOption4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @fontMetrics.GET
  def _getFontMetrics(self) -> QFontMetrics:
    """
    Reads Qt's data member 'QFontMetrics QStyleOption::fontMetrics' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOption. It keeps this object alive while it is held.
    """
    #  reads the data member QFontMetrics QStyleOption::fontMetrics
    address = self.uglySide.call('ritual_get_12QStyleOption11fontMetrics')
    from ..QtGui import QFontMetrics
    return QFontMetrics._cuteInside(address, self)

  @palette.GET
  def _getPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QStyleOption::palette' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStyleOption. It keeps this object alive while it is held.
    """
    #  reads the data member QPalette QStyleOption::palette
    address = self.uglySide.call('ritual_get_12QStyleOption7palette')
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @styleObject.GET
  def _getStyleObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QStyleOption::styleObject'.
    """
    #  reads the data member QObject * QStyleOption::styleObject
    address = self.uglySide.call('ritual_get_12QStyleOption11styleObject')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOption::version'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int QStyleOption::version
    self.uglySide.call('ritual_set_12QStyleOption7version', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOption::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int QStyleOption::type
    self.uglySide.call('ritual_set_12QStyleOption4type', value)

  @state.SET
  def _setState(self, value: QStyle.State) -> None:
    """
    Writes Qt's data member 'QStyle::State QStyleOption::state'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.State):
      raise TypeException('state', value, QStyle.State)
    #  writes the data member QStyle::State QStyleOption::state
    self.uglySide.call('ritual_set_12QStyleOption5state', value.value)

  @direction.SET
  def _setDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection QStyleOption::direction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('direction', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection QStyleOption::direction
    self.uglySide.call('ritual_set_12QStyleOption9direction', value.value)

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QStyleOption::rect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QStyleOption::rect
    self.uglySide.call(
        'ritual_set_12QStyleOption4rect', self._valueOf(value),
    )

  @fontMetrics.SET
  def _setFontMetrics(self, value: QFontMetrics) -> None:
    """
    Writes Qt's data member 'QFontMetrics QStyleOption::fontMetrics'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFontMetrics
    if not isinstance(value, QFontMetrics):
      raise TypeException('fontMetrics', value, QFontMetrics)
    #  writes the data member QFontMetrics QStyleOption::fontMetrics
    self.uglySide.call(
        'ritual_set_12QStyleOption11fontMetrics', self._valueOf(value),
    )

  @palette.SET
  def _setPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QStyleOption::palette'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('palette', value, QPalette)
    #  writes the data member QPalette QStyleOption::palette
    self.uglySide.call(
        'ritual_set_12QStyleOption7palette', self._valueOf(value),
    )

  @styleObject.SET
  def _setStyleObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QStyleOption::styleObject'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('styleObject', value, QObject, NoneType)
    #  writes the data member QObject * QStyleOption::styleObject
    self.uglySide.call(
        'ritual_set_12QStyleOption11styleObject', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOption:
    """
    Gives a new QStyleOption made by Qt's copy constructor: a C++
    QStyleOption of its own, which Python owns, holding what this one holds.
    """
    return QStyleOption(self)

  def __deepcopy__(self, memo: dict) -> QStyleOption:
    """As '__copy__': C++ copies a QStyleOption whole."""
    return QStyleOption(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  def __init__(self, version: int = 1, type: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QStyleOption::QStyleOption(int version,
    int type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstyleoption.html#QStyleOption

    Parameters
    ----------

    version : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QStyleOption::QStyleOption(int version, int type)
    self._noteCreation(QStyleOption, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QStyleOptionC1Eii', version, type,
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOption) -> None:
    """
    Calls Qt's 'QStyleOption::QStyleOption(const QStyleOption &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstyleoption.html#QStyleOption

    Parameters
    ----------

    other : QStyleOption
      Passed on as a value: Qt reads the C++ QStyleOption, which stays
      Python's own.
    """
    #  QStyleOption::QStyleOption(const QStyleOption &other)
    self._noteCreation(QStyleOption, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QStyleOptionC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The class of each number in 'OptionType', and of those that have a
  #  second version.
  __option_classes__ = {
      1: 'QStyleOptionFocusRect', 2: 'QStyleOptionButton',
      3: 'QStyleOptionTab', 4: 'QStyleOptionMenuItem',
      5: 'QStyleOptionFrame', 6: 'QStyleOptionProgressBar',
      7: 'QStyleOptionToolBox', 8: 'QStyleOptionHeader',
      9: 'QStyleOptionDockWidget', 10: 'QStyleOptionViewItem',
      11: 'QStyleOptionTabWidgetFrame', 12: 'QStyleOptionTabBarBase',
      13: 'QStyleOptionRubberBand', 14: 'QStyleOptionToolBar',
      15: 'QStyleOptionGraphicsItem', 983041: 'QStyleOptionSlider',
      983042: 'QStyleOptionSpinBox', 983043: 'QStyleOptionToolButton',
      983044: 'QStyleOptionComboBox', 983045: 'QStyleOptionTitleBar',
      983046: 'QStyleOptionGroupBox', 983047: 'QStyleOptionSizeGrip'}
  __second_versions__ = {
      4: 'QStyleOptionMenuItemV2', 8: 'QStyleOptionHeaderV2'}

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new cute object for an option Qt hands over, of the class its
    type and its version say, as 'qstyleoption_cast' of C++ asks: Qt hands
    each one to 'QStyle.drawControl' as a QStyleOption, and a style of the
    program wants the 'text' of a QStyleOptionButton. Written by hand on
    2026-12-24 (the ledger's P282).

    Parameters
    ----------

    address : int
      Where the QStyleOption is.
    """
    number = Rituals.callFrom(
        'QtWidgets', 'ritual_get_12QStyleOption4type', address)
    name = cls.__option_classes__.get(number, None)
    if number in cls.__second_versions__ and Rituals.callFrom(
        'QtWidgets', 'ritual_get_12QStyleOption7version', address) > 1:
      name = cls.__second_versions__[number]
    if name is None and number >= 983040:
      #  One of the program's own is a QStyleOptionComplex at least.
      name = 'QStyleOptionComplex'
    from .. import QtWidgets
    found = cls if name is None else getattr(QtWidgets, name)
    if found is cls or not issubclass(found, cls):
      return super()._cuteAnew(address)
    return found._cuteAnew(address)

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

  @overload(QWidget)
  def initFrom(self, w: QWidget) -> None:
    """
    Calls Qt's 'void QStyleOption::initFrom(const QWidget *w)'.

    Qt's own words: https://doc.qt.io/qt-6/qstyleoption.html#initFrom

    Parameters
    ----------

    w : QWidget
      Passed on as the address of its C++ object.
    """
    #  void QStyleOption::initFrom(const QWidget *w)
    self.uglySide.call(
        'ritual_ZN12QStyleOption8initFromEPK7QWidget', self._addressOf(w),
    )
