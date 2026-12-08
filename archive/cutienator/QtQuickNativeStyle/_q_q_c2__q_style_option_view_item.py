"""
QQC2::QStyleOptionViewItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionViewItem to be private: it declares the class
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

from ..cute import CuteFlags, CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2


class QStyleOptionViewItem(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionViewItem: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionViewItem.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionViewItem is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionViewItem around as a copy, so every C++
  QQC2::QStyleOptionViewItem behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionViewItem yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionViewItem that Python can read are attributes, 15 in all:
  'displayAlignment', 'decorationAlignment', 'textElideMode',
  'decorationPosition', 'decorationSize', 'font', 'showDecorationSelected',
  'features', 'locale', 'index', 'checkState', 'icon', 'text',
  'viewItemPosition', 'backgroundBrush'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionViewItem &QQC2::QStyleOptionViewItem::operator=(const
    QStyleOptionViewItem &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionViewItem::~QStyleOptionViewItem()': the
    destructor: Python removes its C++ QQC2::QStyleOptionViewItem by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionViewItem is created at the first use, not by
    'QQC2::QStyleOptionViewItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionViewItem back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionViewItem.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionViewItem, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Position(CuteNum):
    """
    The enum 'QQC2::QStyleOptionViewItem::Position' of Qt, with the 4 names
    Qt gives in it.
    """

    Left = Kee[int](0)
    Right = Kee[int](1)
    Top = Kee[int](2)
    Bottom = Kee[int](3)

  class ScrollMode(CuteNum):
    """
    The enum 'QQC2::QStyleOptionViewItem::ScrollMode' of Qt, with the 2 names
    Qt gives in it.
    """

    ScrollPerItem = Kee[int](0)
    ScrollPerPixel = Kee[int](1)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionViewItem::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](10)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionViewItem::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
    """

    Version = Kee[int](4)

  class ViewItemFeature(CuteFlags):
    """
    The flags enum 'QQC2::QStyleOptionViewItem::ViewItemFeature' of Qt, with
    the 6 names Qt gives in it. Qt names the type of its combinations
    'QQC2::QStyleOptionViewItem::ViewItemFeatures'.
    """

    NULL = 0x0
    WrapText = 0x1
    Alternate = 0x2
    HasCheckIndicator = 0x4
    HasDisplay = 0x8
    HasDecoration = 0x10

  ViewItemFeatures = ViewItemFeature

  class ViewItemPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionViewItem::ViewItemPosition' of Qt, with the 5
    names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOptionViewItem'

  #  What C++ makes a QQC2::QStyleOptionViewItem of, unasked, where a
  #  QQC2::QStyleOptionViewItem is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionViewItem is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionViewItem()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionViewItem behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionViewItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionViewItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  displayAlignment = Field()
  decorationAlignment = Field()
  textElideMode = Field()
  decorationPosition = Field()
  decorationSize = Field()
  font = Field()
  showDecorationSelected = Field()
  features = Field()
  locale = Field()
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
    QQC2::QStyleOptionViewItem::displayAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionViewItem::displayAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem16displayAlignment',
    ))

  @decorationAlignment.GET
  def _getDecorationAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionViewItem::decorationAlignment'.
    """
    #  reads the data member Qt::Alignment
    #      QQC2::QStyleOptionViewItem::decorationAlignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem19decorationAlignment',
    ))

  @textElideMode.GET
  def _getTextElideMode(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode
    QQC2::QStyleOptionViewItem::textElideMode'.
    """
    #  reads the data member Qt::TextElideMode
    #      QQC2::QStyleOptionViewItem::textElideMode
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem13textElideMode',
    ))

  @decorationPosition.GET
  def _getDecorationPosition(self) -> Position:
    """
    Reads Qt's data member 'QQC2::QStyleOptionViewItem::Position
    QQC2::QStyleOptionViewItem::decorationPosition'.
    """
    #  reads the data member Position
    #      QQC2::QStyleOptionViewItem::decorationPosition
    return QStyleOptionViewItem.Position(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem18decorationPosition',
    ))

  @decorationSize.GET
  def _getDecorationSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionViewItem::decorationSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionViewItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionViewItem::decorationSize
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem14decorationSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQC2::QStyleOptionViewItem::font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionViewItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QFont QQC2::QStyleOptionViewItem::font
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem4font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @showDecorationSelected.GET
  def _getShowDecorationSelected(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQC2::QStyleOptionViewItem::showDecorationSelected'.
    """
    #  reads the data member bool
    #      QQC2::QStyleOptionViewItem::showDecorationSelected
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem22showDecorationSelected',
    )

  @features.GET
  def _getFeatures(self) -> ViewItemFeatures:
    """
    Reads Qt's data member 'QQC2::QStyleOptionViewItem::ViewItemFeatures
    QQC2::QStyleOptionViewItem::features'.
    """
    #  reads the data member ViewItemFeatures
    #      QQC2::QStyleOptionViewItem::features
    return QStyleOptionViewItem.ViewItemFeatures(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem8features',
    ))

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QQC2::QStyleOptionViewItem::locale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionViewItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QLocale QQC2::QStyleOptionViewItem::locale
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem6locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QQC2::QStyleOptionViewItem::index' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionViewItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QModelIndex QQC2::QStyleOptionViewItem::index
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem5index',
    )
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @checkState.GET
  def _getCheckState(self) -> Qt.CheckState:
    """
    Reads Qt's data member 'Qt::CheckState
    QQC2::QStyleOptionViewItem::checkState'.
    """
    #  reads the data member Qt::CheckState
    #      QQC2::QStyleOptionViewItem::checkState
    return Qt.CheckState(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem10checkState',
    ))

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionViewItem::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionViewItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionViewItem::icon
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem4icon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionViewItem::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionViewItem::text
    return self.uglySide.call('ritual_get_4QQC220QStyleOptionViewItem4text')

  @viewItemPosition.GET
  def _getViewItemPosition(self) -> ViewItemPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionViewItem::ViewItemPosition
    QQC2::QStyleOptionViewItem::viewItemPosition'.
    """
    #  reads the data member ViewItemPosition
    #      QQC2::QStyleOptionViewItem::viewItemPosition
    return QStyleOptionViewItem.ViewItemPosition(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem16viewItemPosition',
    ))

  @backgroundBrush.GET
  def _getBackgroundBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush
    QQC2::QStyleOptionViewItem::backgroundBrush' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QStyleOptionViewItem. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush
    #      QQC2::QStyleOptionViewItem::backgroundBrush
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionViewItem15backgroundBrush',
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
    QQC2::QStyleOptionViewItem::displayAlignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('displayAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionViewItem::displayAlignment
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem16displayAlignment',
        value.value,
    )

  @decorationAlignment.SET
  def _setDecorationAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QQC2::QStyleOptionViewItem::decorationAlignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('decorationAlignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      QQC2::QStyleOptionViewItem::decorationAlignment
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem19decorationAlignment',
        value.value,
    )

  @textElideMode.SET
  def _setTextElideMode(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode
    QQC2::QStyleOptionViewItem::textElideMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('textElideMode', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode
    #      QQC2::QStyleOptionViewItem::textElideMode
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem13textElideMode', value.value,
    )

  @decorationPosition.SET
  def _setDecorationPosition(self, value: Position) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionViewItem::Position
    QQC2::QStyleOptionViewItem::decorationPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.Position):
      raise TypeException(
          'decorationPosition', value, QStyleOptionViewItem.Position)
    #  writes the data member Position
    #      QQC2::QStyleOptionViewItem::decorationPosition
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem18decorationPosition',
        value.value,
    )

  @decorationSize.SET
  def _setDecorationSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQC2::QStyleOptionViewItem::decorationSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('decorationSize', value, QSize)
    #  writes the data member QSize
    #      QQC2::QStyleOptionViewItem::decorationSize
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem14decorationSize',
        self._valueOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQC2::QStyleOptionViewItem::font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQC2::QStyleOptionViewItem::font
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem4font', self._valueOf(value),
    )

  @showDecorationSelected.SET
  def _setShowDecorationSelected(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionViewItem::showDecorationSelected'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('showDecorationSelected', value, bool)
    #  writes the data member bool
    #      QQC2::QStyleOptionViewItem::showDecorationSelected
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem22showDecorationSelected',
        value,
    )

  @features.SET
  def _setFeatures(self, value: ViewItemFeatures) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionViewItem::ViewItemFeatures
    QQC2::QStyleOptionViewItem::features'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.ViewItemFeatures):
      raise TypeException(
          'features', value, QStyleOptionViewItem.ViewItemFeatures)
    #  writes the data member ViewItemFeatures
    #      QQC2::QStyleOptionViewItem::features
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem8features', value.value,
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QQC2::QStyleOptionViewItem::locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QQC2::QStyleOptionViewItem::locale
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem6locale',
        self._valueOf(value),
    )

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QQC2::QStyleOptionViewItem::index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex QQC2::QStyleOptionViewItem::index
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem5index', self._valueOf(value),
    )

  @checkState.SET
  def _setCheckState(self, value: Qt.CheckState) -> None:
    """
    Writes Qt's data member 'Qt::CheckState
    QQC2::QStyleOptionViewItem::checkState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CheckState):
      raise TypeException('checkState', value, Qt.CheckState)
    #  writes the data member Qt::CheckState
    #      QQC2::QStyleOptionViewItem::checkState
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem10checkState', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionViewItem::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionViewItem::icon
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem4icon', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionViewItem::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionViewItem::text
    self.uglySide.call('ritual_set_4QQC220QStyleOptionViewItem4text', value)

  @viewItemPosition.SET
  def _setViewItemPosition(self, value: ViewItemPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionViewItem::ViewItemPosition
    QQC2::QStyleOptionViewItem::viewItemPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionViewItem.ViewItemPosition):
      raise TypeException(
          'viewItemPosition', value, QStyleOptionViewItem.ViewItemPosition)
    #  writes the data member ViewItemPosition
    #      QQC2::QStyleOptionViewItem::viewItemPosition
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem16viewItemPosition',
        value.value,
    )

  @backgroundBrush.SET
  def _setBackgroundBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush
    QQC2::QStyleOptionViewItem::backgroundBrush'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('backgroundBrush', value, QBrush)
    #  writes the data member QBrush
    #      QQC2::QStyleOptionViewItem::backgroundBrush
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionViewItem15backgroundBrush',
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
    Gives a new QQC2::QStyleOptionViewItem made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionViewItem of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionViewItem(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionViewItem:
    """As '__copy__': C++ copies a QQC2::QStyleOptionViewItem whole."""
    return QStyleOptionViewItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionViewItem::QStyleOptionViewItem()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionviewitem.html
    """
    #  QQC2::QStyleOptionViewItem::QStyleOptionViewItem()
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionViewItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionViewItem) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionViewItem::QStyleOptionViewItem(const
    QStyleOptionViewItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionviewitem.html

    Parameters
    ----------

    other : QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionViewItem,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionViewItem::QStyleOptionViewItem(const
    #      QStyleOptionViewItem &other)
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionViewItemC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionViewItem::QStyleOptionViewItem(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionviewitem.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionViewItem::QStyleOptionViewItem(int version)
    self._noteCreation(QStyleOptionViewItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionViewItemC1Ei',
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
