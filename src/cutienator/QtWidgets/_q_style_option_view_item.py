"""
QStyleOptionViewItem binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStyleOptionViewItem(QStyleOption):
  """
  The cute side of Qt's QStyleOptionViewItem: a plain Python object standing
  in front of one C++ QStyleOptionViewItem.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionViewItem is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionViewItem around as a copy, so every C++
  QStyleOptionViewItem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionViewItem yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionViewItem
  that Python can read are attributes, 16 in all: 'displayAlignment',
  'decorationAlignment', 'textElideMode', 'decorationPosition',
  'decorationSize', 'font', 'showDecorationSelected', 'features', 'locale',
  'widget', 'index', 'checkState', 'icon', 'text', 'viewItemPosition',
  'backgroundBrush'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionViewItem &QStyleOptionViewItem::operator=(const
    QStyleOptionViewItem &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionViewItem::~QStyleOptionViewItem()': the destructor:
    Python removes its C++ QStyleOptionViewItem by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionViewItem is created by 'QStyleOptionViewItem(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionViewItem back gives a copy the ritual
    made for Python, in a new cute QStyleOptionViewItem.
  """

  #  The enums Qt writes inside QStyleOptionViewItem, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Position(CuteNum):
    """
    The enum 'QStyleOptionViewItem::Position' of Qt, with the 4 names Qt
    gives in it.
    """

    Left = Kee[int](0)
    Right = Kee[int](1)
    Top = Kee[int](2)
    Bottom = Kee[int](3)

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionViewItem::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](10)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionViewItem::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  class ViewItemFeature(CuteFlags):
    """
    The flags enum 'QStyleOptionViewItem::ViewItemFeature' of Qt, with the 8
    names Qt gives in it. Qt names the type of its combinations
    'QStyleOptionViewItem::ViewItemFeatures'.
    """

    NULL = 0x0
    WrapText = 0x1
    Alternate = 0x2
    HasCheckIndicator = 0x4
    HasDisplay = 0x8
    HasDecoration = 0x10
    IsDecoratedRootColumn = 0x20
    IsDecorationForRootColumn = 0x40

  ViewItemFeatures = ViewItemFeature

  class ViewItemPosition(CuteNum):
    """
    The enum 'QStyleOptionViewItem::ViewItemPosition' of Qt, with the 5 names
    Qt gives in it.
    """

    Invalid = Kee[int](0)
    Beginning = Kee[int](1)
    Middle = Kee[int](2)
    End = Kee[int](3)
    OnlyOne = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionViewItem'

  #  What C++ makes a QStyleOptionViewItem of, unasked, where a
  #  QStyleOptionViewItem is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionViewItem is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionViewItem()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionViewItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleOptionViewItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionViewItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  displayAlignment = Field()
  decorationAlignment = Field()
  textElideMode = Field()
  decorationPosition = Field()
  decorationSize = Field()
  font = Field()
  showDecorationSelected = Field()
  features = Field()
  locale = Field()
  widget = Field()
  index = Field()
  checkState = Field()
  icon = Field()
  text = Field()
  viewItemPosition = Field()
  backgroundBrush = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @displayAlignment.GET
  def _getDisplayAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QStyleOptionViewItem::displayAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QStyleOptionViewItem::displayAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem16displayAlignment',
    ))

  @decorationAlignment.GET
  def _getDecorationAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QStyleOptionViewItem::decorationAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QStyleOptionViewItem::decorationAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem19decorationAlignment',
    ))

  @textElideMode.GET
  def _getTextElideMode(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode
    QStyleOptionViewItem::textElideMode'.
    """
    #  reads the data member Qt::TextElideMode
    #      QStyleOptionViewItem::textElideMode
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem13textElideMode',
    ))

  @decorationPosition.GET
  def _getDecorationPosition(self) -> Position:
    """
    Reads Qt's data member 'QStyleOptionViewItem::Position
    QStyleOptionViewItem::decorationPosition'.
    """
    #  reads the data member Position
    #      QStyleOptionViewItem::decorationPosition
    return QStyleOptionViewItem.Position(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem18decorationPosition',
    ))

  @decorationSize.GET
  def _getDecorationSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QStyleOptionViewItem::decorationSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionViewItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QStyleOptionViewItem::decorationSize
    address = self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem14decorationSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QStyleOptionViewItem::font' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionViewItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QStyleOptionViewItem::font
    address = self.uglySide.call('ritual_get_20QStyleOptionViewItem4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @showDecorationSelected.GET
  def _getShowDecorationSelected(self) -> bool:
    """
    Reads Qt's data member 'bool
    QStyleOptionViewItem::showDecorationSelected'.
    """
    #  reads the data member bool
    #      QStyleOptionViewItem::showDecorationSelected
    return self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem22showDecorationSelected',
    )

  @features.GET
  def _getFeatures(self) -> ViewItemFeatures:
    """
    Reads Qt's data member 'QStyleOptionViewItem::ViewItemFeatures
    QStyleOptionViewItem::features'.
    """
    #  reads the data member ViewItemFeatures QStyleOptionViewItem::features
    return QStyleOptionViewItem.ViewItemFeatures(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem8features',
    ))

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QStyleOptionViewItem::locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOptionViewItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale QStyleOptionViewItem::locale
    address = self.uglySide.call('ritual_get_20QStyleOptionViewItem6locale')
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'const QWidget * QStyleOptionViewItem::widget'.
    """
    #  reads the data member const QWidget * QStyleOptionViewItem::widget
    address = self.uglySide.call('ritual_get_20QStyleOptionViewItem6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QStyleOptionViewItem::index' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionViewItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QModelIndex QStyleOptionViewItem::index
    address = self.uglySide.call('ritual_get_20QStyleOptionViewItem5index')
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @checkState.GET
  def _getCheckState(self) -> Qt.CheckState:
    """
    Reads Qt's data member 'Qt::CheckState QStyleOptionViewItem::checkState'.
    """
    #  reads the data member Qt::CheckState QStyleOptionViewItem::checkState
    return Qt.CheckState(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem10checkState',
    ))

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QStyleOptionViewItem::icon' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionViewItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIcon QStyleOptionViewItem::icon
    address = self.uglySide.call('ritual_get_20QStyleOptionViewItem4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionViewItem::text'.
    """
    #  reads the data member QString QStyleOptionViewItem::text
    return self.uglySide.call('ritual_get_20QStyleOptionViewItem4text')

  @viewItemPosition.GET
  def _getViewItemPosition(self) -> ViewItemPosition:
    """
    Reads Qt's data member 'QStyleOptionViewItem::ViewItemPosition
    QStyleOptionViewItem::viewItemPosition'.
    """
    #  reads the data member ViewItemPosition
    #      QStyleOptionViewItem::viewItemPosition
    return QStyleOptionViewItem.ViewItemPosition(self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem16viewItemPosition',
    ))

  @backgroundBrush.GET
  def _getBackgroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QStyleOptionViewItem::backgroundBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionViewItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QStyleOptionViewItem::backgroundBrush
    address = self.uglySide.call(
        'ritual_get_20QStyleOptionViewItem15backgroundBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @displayAlignment.SET
  def _setDisplayAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QStyleOptionViewItem::displayAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('displayAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QStyleOptionViewItem::displayAlignment
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem16displayAlignment', value.value,
    )

  @decorationAlignment.SET
  def _setDecorationAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QStyleOptionViewItem::decorationAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('decorationAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QStyleOptionViewItem::decorationAlignment
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem19decorationAlignment',
        value.value,
    )

  @textElideMode.SET
  def _setTextElideMode(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode
    QStyleOptionViewItem::textElideMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('textElideMode', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode
    #      QStyleOptionViewItem::textElideMode
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem13textElideMode', value.value,
    )

  @decorationPosition.SET
  def _setDecorationPosition(self, value: Position) -> None:
    """
    Writes Qt's data member 'QStyleOptionViewItem::Position
    QStyleOptionViewItem::decorationPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.Position):
      raise TypeException(
          'decorationPosition', value, QStyleOptionViewItem.Position)
    #  writes the data member Position
    #      QStyleOptionViewItem::decorationPosition
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem18decorationPosition', value.value,
    )

  @decorationSize.SET
  def _setDecorationSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QStyleOptionViewItem::decorationSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('decorationSize', value, QSize)
    #  writes the data member QSize QStyleOptionViewItem::decorationSize
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem14decorationSize',
        self._valueOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QStyleOptionViewItem::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QStyleOptionViewItem::font
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem4font', self._valueOf(value),
    )

  @showDecorationSelected.SET
  def _setShowDecorationSelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QStyleOptionViewItem::showDecorationSelected'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDecorationSelected', value, bool)
    #  writes the data member bool
    #      QStyleOptionViewItem::showDecorationSelected
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem22showDecorationSelected', value,
    )

  @features.SET
  def _setFeatures(self, value: ViewItemFeatures) -> None:
    """
    Writes Qt's data member 'QStyleOptionViewItem::ViewItemFeatures
    QStyleOptionViewItem::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.ViewItemFeatures):
      raise TypeException(
          'features', value, QStyleOptionViewItem.ViewItemFeatures)
    #  writes the data member ViewItemFeatures QStyleOptionViewItem::features
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem8features', value.value,
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QStyleOptionViewItem::locale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QStyleOptionViewItem::locale
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem6locale', self._valueOf(value),
    )

  @widget.SET
  def _setWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'const QWidget * QStyleOptionViewItem::widget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('widget', value, QWidget, NoneType)
    #  writes the data member const QWidget * QStyleOptionViewItem::widget
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem6widget', self._addressOf(value),
    )

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QStyleOptionViewItem::index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex QStyleOptionViewItem::index
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem5index', self._valueOf(value),
    )

  @checkState.SET
  def _setCheckState(self, value: Qt.CheckState) -> None:
    """
    Writes Qt's data member 'Qt::CheckState
    QStyleOptionViewItem::checkState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CheckState):
      raise TypeException('checkState', value, Qt.CheckState)
    #  writes the data member Qt::CheckState QStyleOptionViewItem::checkState
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem10checkState', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QStyleOptionViewItem::icon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QStyleOptionViewItem::icon
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem4icon', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionViewItem::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionViewItem::text
    self.uglySide.call('ritual_set_20QStyleOptionViewItem4text', value)

  @viewItemPosition.SET
  def _setViewItemPosition(self, value: ViewItemPosition) -> None:
    """
    Writes Qt's data member 'QStyleOptionViewItem::ViewItemPosition
    QStyleOptionViewItem::viewItemPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.ViewItemPosition):
      raise TypeException(
          'viewItemPosition', value, QStyleOptionViewItem.ViewItemPosition)
    #  writes the data member ViewItemPosition
    #      QStyleOptionViewItem::viewItemPosition
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem16viewItemPosition', value.value,
    )

  @backgroundBrush.SET
  def _setBackgroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QStyleOptionViewItem::backgroundBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('backgroundBrush', value, QBrush)
    #  writes the data member QBrush QStyleOptionViewItem::backgroundBrush
    self.uglySide.call(
        'ritual_set_20QStyleOptionViewItem15backgroundBrush',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionViewItem:
    """
    Gives a new QStyleOptionViewItem made by Qt's copy constructor: a C++
    QStyleOptionViewItem of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionViewItem(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionViewItem:
    """As '__copy__': C++ copies a QStyleOptionViewItem whole."""
    return QStyleOptionViewItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionViewItem::QStyleOptionViewItem()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionviewitem.html#QStyleOptionViewItem
    """
    #  QStyleOptionViewItem::QStyleOptionViewItem()
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionViewItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionViewItem) -> None:
    """
    Calls Qt's 'QStyleOptionViewItem::QStyleOptionViewItem(const
    QStyleOptionViewItem &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionviewitem.html#QStyleOptionViewItem

    Parameters
    ----------

    other : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QStyleOptionViewItem, which
      stays Python's own.
    """
    #  QStyleOptionViewItem::QStyleOptionViewItem(const QStyleOptionViewItem
    #      &other)
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionViewItemC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionViewItem::QStyleOptionViewItem(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionviewitem.html#QStyleOptionViewItem

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionViewItem::QStyleOptionViewItem(int version)
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionViewItemC1Ei', version,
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
