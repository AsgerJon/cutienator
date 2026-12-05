"""
QQC2::QStyleOptionTitleBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionTitleBar to be private: it declares the class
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

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2


class QStyleOptionTitleBar(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionTitleBar: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionTitleBar.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionTitleBar is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionTitleBar around as a copy, so every C++
  QQC2::QStyleOptionTitleBar behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionTitleBar yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionTitleBar that Python can read are attributes, 4 in all:
  'text', 'icon', 'titleBarState', 'titleBarFlags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTitleBar &QQC2::QStyleOptionTitleBar::operator=(const
    QStyleOptionTitleBar &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionTitleBar::~QStyleOptionTitleBar()': the
    destructor: Python removes its C++ QQC2::QStyleOptionTitleBar by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionTitleBar is created at the first use, not by
    'QQC2::QStyleOptionTitleBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionTitleBar back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionTitleBar.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionTitleBar, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTitleBar::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983045)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionTitleBar::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOptionTitleBar'

  #  What C++ makes a QQC2::QStyleOptionTitleBar of, unasked, where a
  #  QQC2::QStyleOptionTitleBar is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionTitleBar is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionTitleBar()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionTitleBar behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionTitleBarD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionTitleBar, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  text = Field()
  icon = Field()
  titleBarState = Field()
  titleBarFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionTitleBar::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionTitleBar::text
    return self.uglySide.call('ritual_get_4QQC220QStyleOptionTitleBar4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionTitleBar::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionTitleBar. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionTitleBar::icon
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionTitleBar4icon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @titleBarState.GET
  def _getTitleBarState(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionTitleBar::titleBarState'.
    """
    #  reads the data member int QQC2::QStyleOptionTitleBar::titleBarState
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionTitleBar13titleBarState',
    )

  @titleBarFlags.GET
  def _getTitleBarFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags
    QQC2::QStyleOptionTitleBar::titleBarFlags'.
    """
    #  reads the data member Qt::WindowFlags
    #      QQC2::QStyleOptionTitleBar::titleBarFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionTitleBar13titleBarFlags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionTitleBar::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionTitleBar::text
    self.uglySide.call('ritual_set_4QQC220QStyleOptionTitleBar4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionTitleBar::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionTitleBar::icon
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionTitleBar4icon', self._valueOf(value),
    )

  @titleBarState.SET
  def _setTitleBarState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionTitleBar::titleBarState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('titleBarState', value, int)
    #  writes the data member int QQC2::QStyleOptionTitleBar::titleBarState
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionTitleBar13titleBarState', value,
    )

  @titleBarFlags.SET
  def _setTitleBarFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags
    QQC2::QStyleOptionTitleBar::titleBarFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('titleBarFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags
    #      QQC2::QStyleOptionTitleBar::titleBarFlags
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionTitleBar13titleBarFlags', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTitleBar:
    """
    Gives a new QQC2::QStyleOptionTitleBar made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionTitleBar of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionTitleBar(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTitleBar:
    """As '__copy__': C++ copies a QQC2::QStyleOptionTitleBar whole."""
    return QStyleOptionTitleBar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontitlebar.html
    """
    #  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar()
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionTitleBarC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTitleBar) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(const
    QStyleOptionTitleBar &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontitlebar.html

    Parameters
    ----------

    other : QStyleOptionTitleBar
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionTitleBar,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(const
    #      QStyleOptionTitleBar &other)
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionTitleBarC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontitlebar.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(int version)
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionTitleBarC1Ei',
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
