"""
QStyleOptionDockWidget binding of the Qt C++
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
from . import QStyleOption


class QStyleOptionDockWidget(QStyleOption):
  """
  The cute side of Qt's QStyleOptionDockWidget: a plain Python object
  standing in front of one C++ QStyleOptionDockWidget.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionDockWidget is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionDockWidget around as a copy, so every C++
  QStyleOptionDockWidget behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionDockWidget yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionDockWidget
  that Python can read are attributes, 5 in all: 'title', 'closable',
  'movable', 'floatable', 'verticalTitleBar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionDockWidget &QStyleOptionDockWidget::operator=(const
    QStyleOptionDockWidget &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionDockWidget::~QStyleOptionDockWidget()': the destructor:
    Python removes its C++ QStyleOptionDockWidget by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionDockWidget is created by
    'QStyleOptionDockWidget(...)' at once where it is handed a cute object, a
    list, a map or memory, which Qt reads as it is then, as C++ does; else at
    the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionDockWidget back gives a copy the ritual
    made for Python, in a new cute QStyleOptionDockWidget.
  """

  #  The enums Qt writes inside QStyleOptionDockWidget, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionDockWidget::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](9)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionDockWidget::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QStyleOptionDockWidget'

  #  What C++ makes a QStyleOptionDockWidget of, unasked, where a
  #  QStyleOptionDockWidget is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionDockWidget is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionDockWidget()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionDockWidget behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QStyleOptionDockWidgetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionDockWidget, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  title = Field()
  closable = Field()
  movable = Field()
  floatable = Field()
  verticalTitleBar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionDockWidget::title'.
    """
    #  reads the data member QString QStyleOptionDockWidget::title
    return self.uglySide.call('ritual_get_22QStyleOptionDockWidget5title')

  @closable.GET
  def _getClosable(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionDockWidget::closable'.
    """
    #  reads the data member bool QStyleOptionDockWidget::closable
    return self.uglySide.call('ritual_get_22QStyleOptionDockWidget8closable')

  @movable.GET
  def _getMovable(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionDockWidget::movable'.
    """
    #  reads the data member bool QStyleOptionDockWidget::movable
    return self.uglySide.call('ritual_get_22QStyleOptionDockWidget7movable')

  @floatable.GET
  def _getFloatable(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionDockWidget::floatable'.
    """
    #  reads the data member bool QStyleOptionDockWidget::floatable
    return self.uglySide.call(
        'ritual_get_22QStyleOptionDockWidget9floatable',
    )

  @verticalTitleBar.GET
  def _getVerticalTitleBar(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionDockWidget::verticalTitleBar'.
    """
    #  reads the data member bool QStyleOptionDockWidget::verticalTitleBar
    return self.uglySide.call(
        'ritual_get_22QStyleOptionDockWidget16verticalTitleBar',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionDockWidget::title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QStyleOptionDockWidget::title
    self.uglySide.call('ritual_set_22QStyleOptionDockWidget5title', value)

  @closable.SET
  def _setClosable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionDockWidget::closable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closable', value, bool)
    #  writes the data member bool QStyleOptionDockWidget::closable
    self.uglySide.call('ritual_set_22QStyleOptionDockWidget8closable', value)

  @movable.SET
  def _setMovable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionDockWidget::movable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('movable', value, bool)
    #  writes the data member bool QStyleOptionDockWidget::movable
    self.uglySide.call('ritual_set_22QStyleOptionDockWidget7movable', value)

  @floatable.SET
  def _setFloatable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionDockWidget::floatable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('floatable', value, bool)
    #  writes the data member bool QStyleOptionDockWidget::floatable
    self.uglySide.call(
        'ritual_set_22QStyleOptionDockWidget9floatable', value,
    )

  @verticalTitleBar.SET
  def _setVerticalTitleBar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionDockWidget::verticalTitleBar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('verticalTitleBar', value, bool)
    #  writes the data member bool QStyleOptionDockWidget::verticalTitleBar
    self.uglySide.call(
        'ritual_set_22QStyleOptionDockWidget16verticalTitleBar', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionDockWidget:
    """
    Gives a new QStyleOptionDockWidget made by Qt's copy constructor: a C++
    QStyleOptionDockWidget of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionDockWidget(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionDockWidget:
    """As '__copy__': C++ copies a QStyleOptionDockWidget whole."""
    return QStyleOptionDockWidget(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionDockWidget::QStyleOptionDockWidget()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiondockwidget.html#QStyleOptionDockWidget
    """
    #  QStyleOptionDockWidget::QStyleOptionDockWidget()
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionDockWidgetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionDockWidget) -> None:
    """
    Calls Qt's 'QStyleOptionDockWidget::QStyleOptionDockWidget(const
    QStyleOptionDockWidget &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiondockwidget.html#QStyleOptionDockWidget

    Parameters
    ----------

    other : QStyleOptionDockWidget
      Passed on as a value: Qt reads the C++ QStyleOptionDockWidget, which
      stays Python's own.
    """
    #  QStyleOptionDockWidget::QStyleOptionDockWidget(const
    #      QStyleOptionDockWidget &other)
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionDockWidgetC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionDockWidget::QStyleOptionDockWidget(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiondockwidget.html#QStyleOptionDockWidget

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionDockWidget::QStyleOptionDockWidget(int version)
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionDockWidgetC1Ei', version,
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
