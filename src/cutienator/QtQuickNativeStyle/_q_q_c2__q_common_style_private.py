"""
QQC2::QCommonStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qcommonstyle_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QCommonStylePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRect, QSize
  from ..QtGui import QFont, QPainter, QTextOption
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QTextOption = WAIT['QTextOption']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCommonStylePrivate(QQC2.QStylePrivate):
  """
  The cute side of Qt's QQC2::QCommonStylePrivate: a plain Python object
  standing in front of one C++ QQC2::QCommonStylePrivate.

  It is built on the cute 'QQC2::QStylePrivate', as Qt's
  QQC2::QCommonStylePrivate is built on Qt's QQC2::QStylePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQC2::QCommonStylePrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'calculateElidedText',
  'viewItemDrawText', 'viewItemLayout', 'viewItemSize', 'isViewItemCached',
  'toolButtonElideText', 'tabLayout'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQC2::QCommonStylePrivate that
  Python can read are attributes, 5 in all: 'decorationRect', 'displayRect',
  'checkRect', 'cachedOption', 'tabBarcloseButtonIcon'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCommonStyle *QQC2::QCommonStylePrivate::q_func() const':
    takes in Python what 'QCommonStyle *QQC2::QCommonStylePrivate::q_func()'
    takes.
  - Qt's 'QQC2::QCommonStylePrivate::~QCommonStylePrivate()': the destructor:
    Python never removes a C++ QQC2::QCommonStylePrivate.

  What to expect
  --------------

  - The C++ QQC2::QCommonStylePrivate is created at the first use, not by
    'QQC2::QCommonStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQC2::QCommonStylePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QCommonStylePrivate'

  #  A C++ QQC2::QCommonStylePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQC2_QCommonStylePrivate'

  #  The functions Qt calls itself that QQC2::QCommonStylePrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'tabLayout': (
          ('_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOptionTab'
           'EP5QRectS5_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuickNativeStyle:QQC2.QStyleOptionTab'),
               ('address', 'address', 'QtCore:QRect'),
               ('address', 'address', 'QtCore:QRect'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QCommonStylePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  decorationRect = Field()
  displayRect = Field()
  checkRect = Field()
  cachedOption = Field()
  tabBarcloseButtonIcon = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @decorationRect.GET
  def _getDecorationRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QCommonStylePrivate::decorationRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QCommonStylePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQC2::QCommonStylePrivate::decorationRect
    address = self.uglySide.call(
        'ritual_get_4QQC219QCommonStylePrivate14decorationRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @displayRect.GET
  def _getDisplayRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QCommonStylePrivate::displayRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QCommonStylePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQC2::QCommonStylePrivate::displayRect
    address = self.uglySide.call(
        'ritual_get_4QQC219QCommonStylePrivate11displayRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @checkRect.GET
  def _getCheckRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QCommonStylePrivate::checkRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QCommonStylePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQC2::QCommonStylePrivate::checkRect
    address = self.uglySide.call(
        'ritual_get_4QQC219QCommonStylePrivate9checkRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @cachedOption.GET
  def _getCachedOption(self) -> Optional[QQC2.QStyleOptionViewItem]:
    """
    Reads Qt's data member 'QQC2::QStyleOptionViewItem *
    QQC2::QCommonStylePrivate::cachedOption'.
    """
    #  reads the data member QStyleOptionViewItem *
    #      QQC2::QCommonStylePrivate::cachedOption
    address = self.uglySide.call(
        'ritual_get_4QQC219QCommonStylePrivate12cachedOption',
    )
    return QQC2.QStyleOptionViewItem._cuteAt(address)

  @tabBarcloseButtonIcon.GET
  def _getTabBarcloseButtonIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon
    QQC2::QCommonStylePrivate::tabBarcloseButtonIcon' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQC2::QCommonStylePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon
    #      QQC2::QCommonStylePrivate::tabBarcloseButtonIcon
    address = self.uglySide.call(
        'ritual_get_4QQC219QCommonStylePrivate21tabBarcloseButtonIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @overload(
      str, QTextOption, QFont, QRect, Qt.Alignment, Qt.TextElideMode, int,
      bool, QPointF,
  )
  @overload(
      str, QTextOption, QFont, QRect, Qt.Alignment, Qt.TextElideMode, int,
      bool, NoneType,
  )
  def calculateElidedText(
      self,
      text: str,
      textOption: QTextOption,
      font: QFont,
      textRect: QRect,
      valign: Qt.Alignment,
      textElideMode: Qt.TextElideMode,
      flags: int,
      lastVisibleLineShouldBeElided: bool,
      paintStartPosition: Optional[QPointF],
  ) -> str:
    """
    Calls Qt's 'QString QQC2::QCommonStylePrivate::calculateElidedText(const
    QString &text, const QTextOption &textOption, const QFont &font, const
    QRect &textRect, const Qt::Alignment valign, Qt::TextElideMode
    textElideMode, int flags, bool lastVisibleLineShouldBeElided, QPointF
    *paintStartPosition) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#calculateElidedText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    textOption : QTextOption
      Passed on as a value: Qt reads the C++ QTextOption, which stays
      Python's own.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    textRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    valign : Qt.Alignment
      Passed on as its number.

    textElideMode : Qt.TextElideMode
      Passed on as its number.

    flags : int
      Passed on as it is.

    lastVisibleLineShouldBeElided : bool
      Passed on as it is.

    paintStartPosition : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQC2::QCommonStylePrivate::calculateElidedText(const QString
    #      &text, const QTextOption &textOption, const QFont &font, const
    #      QRect &textRect, const Qt::Alignment valign, Qt::TextElideMode
    #      textElideMode, int flags, bool lastVisibleLineShouldBeElided,
    #      QPointF *paintStartPosition) const
    return self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate19calculateElidedTextERK7QStri'
        'ngRK11QTextOptionRK5QFontRK5QRect6QFlagsIN2Qt13AlignmentFlagEENSE_'
        '13TextElideModeEibP7QPointF',
        text, self._valueOf(textOption), self._valueOf(font),
        self._valueOf(textRect), valign.value, textElideMode.value, flags,
        lastVisibleLineShouldBeElided, self._addressOf(paintStartPosition,
        'QPointF'),
    )

  @overload(WAIT['QQC2.QStyleOptionViewItem'], int)
  @overload(NoneType, int)
  def viewItemSize(
      self,
      option: Optional[QQC2.QStyleOptionViewItem],
      role: int,
  ) -> QSize:
    """
    Calls Qt's 'QSize QQC2::QCommonStylePrivate::viewItemSize(const
    QStyleOptionViewItem *option, int role) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#viewItemSize

    Parameters
    ----------

    option : Optional[QQC2.QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    role : int
      Passed on as it is.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQC2::QCommonStylePrivate::viewItemSize(const
    #      QStyleOptionViewItem *option, int role) const
    address = self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate12viewItemSizeEPKNS_20QStyleOp'
        'tionViewItemEi',
        self._addressOf(option), role,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(WAIT['QQC2.QStyleOptionViewItem'])
  def isViewItemCached(self, option: QQC2.QStyleOptionViewItem) -> bool:
    """
    Calls Qt's 'bool QQC2::QCommonStylePrivate::isViewItemCached(const
    QStyleOptionViewItem &option) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#isViewItemCached

    Parameters
    ----------

    option : QQC2.QStyleOptionViewItem
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionViewItem,
      which stays Python's own.
    """
    #  bool QQC2::QCommonStylePrivate::isViewItemCached(const
    #      QStyleOptionViewItem &option) const
    return self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate16isViewItemCachedERKNS_20QSty'
        'leOptionViewItemE',
        self._valueOf(option),
    )

  @overload(WAIT['QQC2.QStyleOptionToolButton'], QRect, int)
  @overload(NoneType, QRect, int)
  def toolButtonElideText(
      self,
      toolbutton: Optional[QQC2.QStyleOptionToolButton],
      textRect: QRect,
      flags: int,
  ) -> str:
    """
    Calls Qt's 'QString QQC2::QCommonStylePrivate::toolButtonElideText(const
    QStyleOptionToolButton *toolbutton, const QRect &textRect, int flags)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#toolButtonElideText

    Parameters
    ----------

    toolbutton : Optional[QQC2.QStyleOptionToolButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    flags : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQC2::QCommonStylePrivate::toolButtonElideText(const
    #      QStyleOptionToolButton *toolbutton, const QRect &textRect, int
    #      flags) const
    return self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate19toolButtonElideTextEPKNS_22Q'
        'StyleOptionToolButtonERK5QRecti',
        self._addressOf(toolbutton), self._valueOf(textRect), flags,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @decorationRect.SET
  def _setDecorationRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QQC2::QCommonStylePrivate::decorationRect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('decorationRect', value, QRect)
    #  writes the data member QRect QQC2::QCommonStylePrivate::decorationRect
    self.uglySide.call(
        'ritual_set_4QQC219QCommonStylePrivate14decorationRect',
        self._valueOf(value),
    )

  @displayRect.SET
  def _setDisplayRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QCommonStylePrivate::displayRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('displayRect', value, QRect)
    #  writes the data member QRect QQC2::QCommonStylePrivate::displayRect
    self.uglySide.call(
        'ritual_set_4QQC219QCommonStylePrivate11displayRect',
        self._valueOf(value),
    )

  @checkRect.SET
  def _setCheckRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QCommonStylePrivate::checkRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('checkRect', value, QRect)
    #  writes the data member QRect QQC2::QCommonStylePrivate::checkRect
    self.uglySide.call(
        'ritual_set_4QQC219QCommonStylePrivate9checkRect',
        self._valueOf(value),
    )

  @cachedOption.SET
  def _setCachedOption(self, value: QQC2.QStyleOptionViewItem) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionViewItem *
    QQC2::QCommonStylePrivate::cachedOption'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQC2.QStyleOptionViewItem, NoneType)):
      raise TypeException(
          'cachedOption', value, QQC2.QStyleOptionViewItem, NoneType)
    #  writes the data member QStyleOptionViewItem *
    #      QQC2::QCommonStylePrivate::cachedOption
    self.uglySide.call(
        'ritual_set_4QQC219QCommonStylePrivate12cachedOption',
        self._addressOf(value),
    )

  @tabBarcloseButtonIcon.SET
  def _setTabBarcloseButtonIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon
    QQC2::QCommonStylePrivate::tabBarcloseButtonIcon'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('tabBarcloseButtonIcon', value, QIcon)
    #  writes the data member QIcon
    #      QQC2::QCommonStylePrivate::tabBarcloseButtonIcon
    self.uglySide.call(
        'ritual_set_4QQC219QCommonStylePrivate21tabBarcloseButtonIcon',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QCommonStylePrivate::QCommonStylePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#QCommonStylePrivate
    """
    #  QQC2::QCommonStylePrivate::QCommonStylePrivate()
    self._noteCreation(QCommonStylePrivate, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QCommonStylePrivateC1Ev',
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

  def q_func(self) -> Optional[QQC2.QCommonStyle]:
    """
    Calls Qt's 'QCommonStyle *QQC2::QCommonStylePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#q_func

    Returns
    -------

    Optional[QQC2.QCommonStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCommonStyle *QQC2::QCommonStylePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN4QQC219QCommonStylePrivate6q_funcEv',
    )
    return QQC2.QCommonStyle._cuteAt(address)

  @overload(QPainter, WAIT['QQC2.QStyleOptionViewItem'], QRect)
  @overload(QPainter, NoneType, QRect)
  @overload(NoneType, WAIT['QQC2.QStyleOptionViewItem'], QRect)
  @overload(NoneType, NoneType, QRect)
  def viewItemDrawText(
      self,
      p: Optional[QPainter],
      option: Optional[QQC2.QStyleOptionViewItem],
      rect: QRect,
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStylePrivate::viewItemDrawText(QPainter *p,
    const QStyleOptionViewItem *option, const QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#viewItemDrawText

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    option : Optional[QQC2.QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QQC2::QCommonStylePrivate::viewItemDrawText(QPainter *p, const
    #      QStyleOptionViewItem *option, const QRect &rect) const
    self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate16viewItemDrawTextEP8QPainterP'
        'KNS_20QStyleOptionViewItemERK5QRect',
        self._addressOf(p), self._addressOf(option), self._valueOf(rect),
    )

  @overload(WAIT['QQC2.QStyleOptionViewItem'], QRect, QRect, QRect, bool)
  @overload(WAIT['QQC2.QStyleOptionViewItem'], QRect, QRect, NoneType, bool)
  @overload(WAIT['QQC2.QStyleOptionViewItem'], QRect, NoneType, QRect, bool)
  @overload(
      WAIT['QQC2.QStyleOptionViewItem'], QRect, NoneType, NoneType, bool,
  )
  @overload(WAIT['QQC2.QStyleOptionViewItem'], NoneType, QRect, QRect, bool)
  @overload(
      WAIT['QQC2.QStyleOptionViewItem'], NoneType, QRect, NoneType, bool,
  )
  @overload(
      WAIT['QQC2.QStyleOptionViewItem'], NoneType, NoneType, QRect, bool,
  )
  @overload(
      WAIT['QQC2.QStyleOptionViewItem'], NoneType, NoneType, NoneType, bool,
  )
  @overload(NoneType, QRect, QRect, QRect, bool)
  @overload(NoneType, QRect, QRect, NoneType, bool)
  @overload(NoneType, QRect, NoneType, QRect, bool)
  @overload(NoneType, QRect, NoneType, NoneType, bool)
  @overload(NoneType, NoneType, QRect, QRect, bool)
  @overload(NoneType, NoneType, QRect, NoneType, bool)
  @overload(NoneType, NoneType, NoneType, QRect, bool)
  @overload(NoneType, NoneType, NoneType, NoneType, bool)
  def viewItemLayout(
      self,
      opt: Optional[QQC2.QStyleOptionViewItem],
      checkRect: Optional[QRect],
      pixmapRect: Optional[QRect],
      textRect: Optional[QRect],
      sizehint: bool,
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStylePrivate::viewItemLayout(const
    QStyleOptionViewItem *opt, QRect *checkRect, QRect *pixmapRect, QRect
    *textRect, bool sizehint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#viewItemLayout

    Parameters
    ----------

    opt : Optional[QQC2.QStyleOptionViewItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    checkRect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pixmapRect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textRect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sizehint : bool
      Passed on as it is.
    """
    #  void QQC2::QCommonStylePrivate::viewItemLayout(const
    #      QStyleOptionViewItem *opt, QRect *checkRect, QRect *pixmapRect,
    #      QRect *textRect, bool sizehint) const
    self.uglySide.call(
        'ritual_ZNK4QQC219QCommonStylePrivate14viewItemLayoutEPKNS_20QStyle'
        'OptionViewItemEP5QRectS5_S5_b',
        self._addressOf(opt), self._addressOf(checkRect),
        self._addressOf(pixmapRect), self._addressOf(textRect), sizehint,
    )

  @overload(WAIT['QQC2.QStyleOptionTab'], QRect, QRect)
  @overload(WAIT['QQC2.QStyleOptionTab'], QRect, NoneType)
  @overload(WAIT['QQC2.QStyleOptionTab'], NoneType, QRect)
  @overload(WAIT['QQC2.QStyleOptionTab'], NoneType, NoneType)
  @overload(NoneType, QRect, QRect)
  @overload(NoneType, QRect, NoneType)
  @overload(NoneType, NoneType, QRect)
  @overload(NoneType, NoneType, NoneType)
  def tabLayout(
      self,
      opt: Optional[QQC2.QStyleOptionTab],
      textRect: Optional[QRect],
      pixmapRect: Optional[QRect],
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStylePrivate::tabLayout(const
    QStyleOptionTab *opt, QRect *textRect, QRect *pixmapRect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyleprivate.html#tabLayout

    Parameters
    ----------

    opt : Optional[QQC2.QStyleOptionTab]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textRect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pixmapRect : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQC2::QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt,
    #      QRect *textRect, QRect *pixmapRect) const
    ritual = (
        'ritual_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOption'
        'TabEP5QRectS5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyle'
          'OptionTabEP5QRectS5_')
    self.uglySide.call(
        ritual,
        self._addressOf(opt), self._addressOf(textRect),
        self._addressOf(pixmapRect),
    )
