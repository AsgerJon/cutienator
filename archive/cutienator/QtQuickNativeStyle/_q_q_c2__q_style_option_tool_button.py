"""
QQC2::QStyleOptionToolButton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionToolButton to be private: it declares the class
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


class QStyleOptionToolButton(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionToolButton: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionToolButton.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionToolButton is built on Qt's QQC2::QStyleOptionComplex,
  and has everything that class has.

  C++ hands a QQC2::QStyleOptionToolButton around as a copy, so every C++
  QQC2::QStyleOptionToolButton behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionToolButton yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionToolButton that Python can read are attributes, 8 in all:
  'features', 'icon', 'iconSize', 'text', 'arrowType', 'toolButtonStyle',
  'pos', 'font'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionToolButton
    &QQC2::QStyleOptionToolButton::operator=(const QStyleOptionToolButton
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQC2::QStyleOptionToolButton::~QStyleOptionToolButton()': the
    destructor: Python removes its C++ QQC2::QStyleOptionToolButton by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionToolButton is created at the first use, not by
    'QQC2::QStyleOptionToolButton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionToolButton back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionToolButton.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionToolButton, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolButton::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](983043)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolButton::StyleOptionVersion' of Qt, with
    the 1 names Qt gives in it.
    """

    Version = Kee[int](1)

  class ToolButtonFeature(CuteFlags):
    """
    The flags enum 'QQC2::QStyleOptionToolButton::ToolButtonFeature' of Qt,
    with the 6 names Qt gives in it. Qt names the type of its combinations
    'QQC2::QStyleOptionToolButton::ToolButtonFeatures'.
    """

    NULL = 0x0
    Arrow = 0x1
    Menu = 0x4
    MenuButtonPopup = 0x4
    PopupDelay = 0x8
    HasMenu = 0x10

  ToolButtonFeatures = ToolButtonFeature

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionToolButton'

  #  What C++ makes a QQC2::QStyleOptionToolButton of, unasked, where a
  #  QQC2::QStyleOptionToolButton is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionToolButton is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionToolButton()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionToolButton behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC222QStyleOptionToolButtonD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionToolButton, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  features = Field()
  icon = Field()
  iconSize = Field()
  text = Field()
  arrowType = Field()
  toolButtonStyle = Field()
  pos = Field()
  font = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @features.GET
  def _getFeatures(self) -> ToolButtonFeatures:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolButton::ToolButtonFeatures
    QQC2::QStyleOptionToolButton::features'.
    """
    #  reads the data member ToolButtonFeatures
    #      QQC2::QStyleOptionToolButton::features
    return QStyleOptionToolButton.ToolButtonFeatures(self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton8features',
    ))

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionToolButton::icon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionToolButton. It keeps this
    object alive while it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionToolButton::icon
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton4icon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQC2::QStyleOptionToolButton::iconSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionToolButton. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QQC2::QStyleOptionToolButton::iconSize
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionToolButton::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionToolButton::text
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton4text',
    )

  @arrowType.GET
  def _getArrowType(self) -> Qt.ArrowType:
    """
    Reads Qt's data member 'Qt::ArrowType
    QQC2::QStyleOptionToolButton::arrowType'.
    """
    #  reads the data member Qt::ArrowType
    #      QQC2::QStyleOptionToolButton::arrowType
    return Qt.ArrowType(self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton9arrowType',
    ))

  @toolButtonStyle.GET
  def _getToolButtonStyle(self) -> Qt.ToolButtonStyle:
    """
    Reads Qt's data member 'Qt::ToolButtonStyle
    QQC2::QStyleOptionToolButton::toolButtonStyle'.
    """
    #  reads the data member Qt::ToolButtonStyle
    #      QQC2::QStyleOptionToolButton::toolButtonStyle
    return Qt.ToolButtonStyle(self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton15toolButtonStyle',
    ))

  @pos.GET
  def _getPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QQC2::QStyleOptionToolButton::pos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionToolButton. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPoint QQC2::QStyleOptionToolButton::pos
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton3pos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQC2::QStyleOptionToolButton::font' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionToolButton. It keeps this
    object alive while it is held.
    """
    #  reads the data member QFont QQC2::QStyleOptionToolButton::font
    address = self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionToolButton4font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @features.SET
  def _setFeatures(self, value: ToolButtonFeatures) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolButton::ToolButtonFeatures
    QQC2::QStyleOptionToolButton::features'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolButton.ToolButtonFeatures):
      raise TypeException(
          'features', value, QStyleOptionToolButton.ToolButtonFeatures)
    #  writes the data member ToolButtonFeatures
    #      QQC2::QStyleOptionToolButton::features
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton8features', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionToolButton::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionToolButton::icon
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton4icon',
        self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQC2::QStyleOptionToolButton::iconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QQC2::QStyleOptionToolButton::iconSize
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton8iconSize',
        self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionToolButton::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionToolButton::text
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton4text', value,
    )

  @arrowType.SET
  def _setArrowType(self, value: Qt.ArrowType) -> None:
    """
    Writes Qt's data member 'Qt::ArrowType
    QQC2::QStyleOptionToolButton::arrowType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ArrowType):
      raise TypeException('arrowType', value, Qt.ArrowType)
    #  writes the data member Qt::ArrowType
    #      QQC2::QStyleOptionToolButton::arrowType
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton9arrowType', value.value,
    )

  @toolButtonStyle.SET
  def _setToolButtonStyle(self, value: Qt.ToolButtonStyle) -> None:
    """
    Writes Qt's data member 'Qt::ToolButtonStyle
    QQC2::QStyleOptionToolButton::toolButtonStyle'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ToolButtonStyle):
      raise TypeException('toolButtonStyle', value, Qt.ToolButtonStyle)
    #  writes the data member Qt::ToolButtonStyle
    #      QQC2::QStyleOptionToolButton::toolButtonStyle
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton15toolButtonStyle',
        value.value,
    )

  @pos.SET
  def _setPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QQC2::QStyleOptionToolButton::pos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('pos', value, QPoint)
    #  writes the data member QPoint QQC2::QStyleOptionToolButton::pos
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton3pos', self._valueOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQC2::QStyleOptionToolButton::font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQC2::QStyleOptionToolButton::font
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionToolButton4font',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionToolButton:
    """
    Gives a new QQC2::QStyleOptionToolButton made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionToolButton of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionToolButton(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionToolButton:
    """As '__copy__': C++ copies a QQC2::QStyleOptionToolButton whole."""
    return QStyleOptionToolButton(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolButton::QStyleOptionToolButton()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbutton.html
    """
    #  QQC2::QStyleOptionToolButton::QStyleOptionToolButton()
    self._noteCreation(QStyleOptionToolButton, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionToolButtonC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionToolButton) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolButton::QStyleOptionToolButton(const
    QStyleOptionToolButton &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbutton.html

    Parameters
    ----------

    other : QStyleOptionToolButton
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionToolButton,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionToolButton::QStyleOptionToolButton(const
    #      QStyleOptionToolButton &other)
    self._noteCreation(QStyleOptionToolButton, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC222QStyleOptionToolButtonC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolButton::QStyleOptionToolButton(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbutton.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionToolButton::QStyleOptionToolButton(int version)
    self._noteCreation(QStyleOptionToolButton, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionToolButtonC1Ei',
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
