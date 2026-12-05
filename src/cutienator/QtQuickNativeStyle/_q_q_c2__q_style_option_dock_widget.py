"""
QQC2::QStyleOptionDockWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionDockWidget to be private: it declares the class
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
from . import QQC2


class QStyleOptionDockWidget(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionDockWidget: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionDockWidget.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionDockWidget is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionDockWidget around as a copy, so every C++
  QQC2::QStyleOptionDockWidget behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionDockWidget yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionDockWidget that Python can read are attributes, 5 in all:
  'title', 'closable', 'movable', 'floatable', 'verticalTitleBar'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionDockWidget
    &QQC2::QStyleOptionDockWidget::operator=(const QStyleOptionDockWidget
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QQC2::QStyleOptionDockWidget::~QStyleOptionDockWidget()': the
    destructor: Python removes its C++ QQC2::QStyleOptionDockWidget by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionDockWidget is created at the first use, not by
    'QQC2::QStyleOptionDockWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionDockWidget back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionDockWidget.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionDockWidget, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionDockWidget::StyleOptionType' of Qt, with the
    1 names Qt gives in it.
    """

    Type = Kee[int](9)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionDockWidget::StyleOptionVersion' of Qt, with
    the 1 names Qt gives in it.
    """

    Version = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionDockWidget'

  #  What C++ makes a QQC2::QStyleOptionDockWidget of, unasked, where a
  #  QQC2::QStyleOptionDockWidget is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionDockWidget is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionDockWidget()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionDockWidget behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC222QStyleOptionDockWidgetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionDockWidget, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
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
    Reads Qt's data member 'QString QQC2::QStyleOptionDockWidget::title'.
    """
    #  reads the data member QString QQC2::QStyleOptionDockWidget::title
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionDockWidget5title',
    )

  @closable.GET
  def _getClosable(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionDockWidget::closable'.
    """
    #  reads the data member bool QQC2::QStyleOptionDockWidget::closable
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionDockWidget8closable',
    )

  @movable.GET
  def _getMovable(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionDockWidget::movable'.
    """
    #  reads the data member bool QQC2::QStyleOptionDockWidget::movable
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionDockWidget7movable',
    )

  @floatable.GET
  def _getFloatable(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionDockWidget::floatable'.
    """
    #  reads the data member bool QQC2::QStyleOptionDockWidget::floatable
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionDockWidget9floatable',
    )

  @verticalTitleBar.GET
  def _getVerticalTitleBar(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQC2::QStyleOptionDockWidget::verticalTitleBar'.
    """
    #  reads the data member bool
    #      QQC2::QStyleOptionDockWidget::verticalTitleBar
    return self.uglySide.call(
        'ritual_get_4QQC222QStyleOptionDockWidget16verticalTitleBar',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionDockWidget::title'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QQC2::QStyleOptionDockWidget::title
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionDockWidget5title', value,
    )

  @closable.SET
  def _setClosable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionDockWidget::closable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closable', value, bool)
    #  writes the data member bool QQC2::QStyleOptionDockWidget::closable
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionDockWidget8closable', value,
    )

  @movable.SET
  def _setMovable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionDockWidget::movable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('movable', value, bool)
    #  writes the data member bool QQC2::QStyleOptionDockWidget::movable
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionDockWidget7movable', value,
    )

  @floatable.SET
  def _setFloatable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionDockWidget::floatable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('floatable', value, bool)
    #  writes the data member bool QQC2::QStyleOptionDockWidget::floatable
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionDockWidget9floatable', value,
    )

  @verticalTitleBar.SET
  def _setVerticalTitleBar(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionDockWidget::verticalTitleBar'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('verticalTitleBar', value, bool)
    #  writes the data member bool
    #      QQC2::QStyleOptionDockWidget::verticalTitleBar
    self.uglySide.call(
        'ritual_set_4QQC222QStyleOptionDockWidget16verticalTitleBar', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionDockWidget:
    """
    Gives a new QQC2::QStyleOptionDockWidget made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionDockWidget of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionDockWidget(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionDockWidget:
    """As '__copy__': C++ copies a QQC2::QStyleOptionDockWidget whole."""
    return QStyleOptionDockWidget(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiondockwidget.html
    """
    #  QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget()
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionDockWidgetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionDockWidget) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget(const
    QStyleOptionDockWidget &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiondockwidget.html

    Parameters
    ----------

    other : QStyleOptionDockWidget
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionDockWidget,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget(const
    #      QStyleOptionDockWidget &other)
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC222QStyleOptionDockWidgetC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget(int version)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiondockwidget.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionDockWidget::QStyleOptionDockWidget(int version)
    self._noteCreation(QStyleOptionDockWidget, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC222QStyleOptionDockWidgetC1Ei',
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
