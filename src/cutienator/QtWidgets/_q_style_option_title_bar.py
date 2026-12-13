"""
QStyleOptionTitleBar binding of the Qt C++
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

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QStyleOptionComplex


class QStyleOptionTitleBar(QStyleOptionComplex):
  """
  The cute side of Qt's QStyleOptionTitleBar: a plain Python object standing
  in front of one C++ QStyleOptionTitleBar.

  It is built on the cute 'QStyleOptionComplex', as Qt's QStyleOptionTitleBar
  is built on Qt's QStyleOptionComplex, and has everything that class has.

  C++ hands a QStyleOptionTitleBar around as a copy, so every C++
  QStyleOptionTitleBar behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionTitleBar yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionTitleBar
  that Python can read are attributes, 4 in all: 'text', 'icon',
  'titleBarState', 'titleBarFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTitleBar &QStyleOptionTitleBar::operator=(const
    QStyleOptionTitleBar &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionTitleBar::~QStyleOptionTitleBar()': the destructor:
    Python removes its C++ QStyleOptionTitleBar by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionTitleBar is created by 'QStyleOptionTitleBar(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionTitleBar back gives a copy the ritual
    made for Python, in a new cute QStyleOptionTitleBar.
  """

  #  The enums Qt writes inside QStyleOptionTitleBar, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionTitleBar::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](983045)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionTitleBar::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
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
  __qt_class__ = 'QStyleOptionTitleBar'

  #  What C++ makes a QStyleOptionTitleBar of, unasked, where a
  #  QStyleOptionTitleBar is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionTitleBar is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionTitleBar()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionTitleBar behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleOptionTitleBarD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionTitleBar, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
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
    Reads Qt's data member 'QString QStyleOptionTitleBar::text'.
    """
    #  reads the data member QString QStyleOptionTitleBar::text
    return self.uglySide.call('ritual_get_20QStyleOptionTitleBar4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QStyleOptionTitleBar::icon' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionTitleBar. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIcon QStyleOptionTitleBar::icon
    address = self.uglySide.call('ritual_get_20QStyleOptionTitleBar4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @titleBarState.GET
  def _getTitleBarState(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionTitleBar::titleBarState'.
    """
    #  reads the data member int QStyleOptionTitleBar::titleBarState
    return self.uglySide.call(
        'ritual_get_20QStyleOptionTitleBar13titleBarState',
    )

  @titleBarFlags.GET
  def _getTitleBarFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags
    QStyleOptionTitleBar::titleBarFlags'.
    """
    #  reads the data member Qt::WindowFlags
    #      QStyleOptionTitleBar::titleBarFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_20QStyleOptionTitleBar13titleBarFlags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionTitleBar::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionTitleBar::text
    self.uglySide.call('ritual_set_20QStyleOptionTitleBar4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QStyleOptionTitleBar::icon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QStyleOptionTitleBar::icon
    self.uglySide.call(
        'ritual_set_20QStyleOptionTitleBar4icon', self._valueOf(value),
    )

  @titleBarState.SET
  def _setTitleBarState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionTitleBar::titleBarState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('titleBarState', value, int)
    #  writes the data member int QStyleOptionTitleBar::titleBarState
    self.uglySide.call(
        'ritual_set_20QStyleOptionTitleBar13titleBarState', value,
    )

  @titleBarFlags.SET
  def _setTitleBarFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags
    QStyleOptionTitleBar::titleBarFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('titleBarFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags
    #      QStyleOptionTitleBar::titleBarFlags
    self.uglySide.call(
        'ritual_set_20QStyleOptionTitleBar13titleBarFlags', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTitleBar:
    """
    Gives a new QStyleOptionTitleBar made by Qt's copy constructor: a C++
    QStyleOptionTitleBar of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionTitleBar(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTitleBar:
    """As '__copy__': C++ copies a QStyleOptionTitleBar whole."""
    return QStyleOptionTitleBar(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTitleBar::QStyleOptionTitleBar()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontitlebar.html#QStyleOptionTitleBar
    """
    #  QStyleOptionTitleBar::QStyleOptionTitleBar()
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionTitleBarC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTitleBar) -> None:
    """
    Calls Qt's 'QStyleOptionTitleBar::QStyleOptionTitleBar(const
    QStyleOptionTitleBar &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontitlebar.html#QStyleOptionTitleBar

    Parameters
    ----------

    other : QStyleOptionTitleBar
      Passed on as a value: Qt reads the C++ QStyleOptionTitleBar, which
      stays Python's own.
    """
    #  QStyleOptionTitleBar::QStyleOptionTitleBar(const QStyleOptionTitleBar
    #      &other)
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionTitleBarC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTitleBar::QStyleOptionTitleBar(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontitlebar.html#QStyleOptionTitleBar

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionTitleBar::QStyleOptionTitleBar(int version)
    self._noteCreation(QStyleOptionTitleBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionTitleBarC1Ei', version,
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
