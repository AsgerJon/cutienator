"""
QStyleOptionTabBarBase binding of the Qt C++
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
from . import QStyleOption, QTabBar


class QStyleOptionTabBarBase(QStyleOption):
  """
  The cute side of Qt's QStyleOptionTabBarBase: a plain Python object
  standing in front of one C++ QStyleOptionTabBarBase.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionTabBarBase is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionTabBarBase around as a copy, so every C++
  QStyleOptionTabBarBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionTabBarBase yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionTabBarBase
  that Python can read are attributes, 4 in all: 'shape', 'tabBarRect',
  'selectedTabRect', 'documentMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionTabBarBase &QStyleOptionTabBarBase::operator=(const
    QStyleOptionTabBarBase &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionTabBarBase::~QStyleOptionTabBarBase()': the destructor:
    Python removes its C++ QStyleOptionTabBarBase by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionTabBarBase is created by
    'QStyleOptionTabBarBase(...)' at once where it is handed a cute object, a
    list, a map or memory, which Qt reads as it is then, as C++ does; else at
    the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionTabBarBase back gives a copy the ritual
    made for Python, in a new cute QStyleOptionTabBarBase.
  """

  #  The enums Qt writes inside QStyleOptionTabBarBase, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionTabBarBase::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](12)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionTabBarBase::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QStyleOptionTabBarBase'

  #  What C++ makes a QStyleOptionTabBarBase of, unasked, where a
  #  QStyleOptionTabBarBase is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionTabBarBase is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionTabBarBase()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionTabBarBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QStyleOptionTabBarBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionTabBarBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  shape = Field()
  tabBarRect = Field()
  selectedTabRect = Field()
  documentMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.GET
  def _getShape(self) -> QTabBar.Shape:
    """
    Reads Qt's data member 'QTabBar::Shape QStyleOptionTabBarBase::shape'.
    """
    #  reads the data member QTabBar::Shape QStyleOptionTabBarBase::shape
    return QTabBar.Shape(self.uglySide.call(
        'ritual_get_22QStyleOptionTabBarBase5shape',
    ))

  @tabBarRect.GET
  def _getTabBarRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QStyleOptionTabBarBase::tabBarRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionTabBarBase. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QStyleOptionTabBarBase::tabBarRect
    address = self.uglySide.call(
        'ritual_get_22QStyleOptionTabBarBase10tabBarRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @selectedTabRect.GET
  def _getSelectedTabRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QStyleOptionTabBarBase::selectedTabRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionTabBarBase. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QStyleOptionTabBarBase::selectedTabRect
    address = self.uglySide.call(
        'ritual_get_22QStyleOptionTabBarBase15selectedTabRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionTabBarBase::documentMode'.
    """
    #  reads the data member bool QStyleOptionTabBarBase::documentMode
    return self.uglySide.call(
        'ritual_get_22QStyleOptionTabBarBase12documentMode',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shape.SET
  def _setShape(self, value: QTabBar.Shape) -> None:
    """
    Writes Qt's data member 'QTabBar::Shape QStyleOptionTabBarBase::shape'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTabBar.Shape):
      raise TypeException('shape', value, QTabBar.Shape)
    #  writes the data member QTabBar::Shape QStyleOptionTabBarBase::shape
    self.uglySide.call(
        'ritual_set_22QStyleOptionTabBarBase5shape', value.value,
    )

  @tabBarRect.SET
  def _setTabBarRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QStyleOptionTabBarBase::tabBarRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('tabBarRect', value, QRect)
    #  writes the data member QRect QStyleOptionTabBarBase::tabBarRect
    self.uglySide.call(
        'ritual_set_22QStyleOptionTabBarBase10tabBarRect',
        self._valueOf(value),
    )

  @selectedTabRect.SET
  def _setSelectedTabRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QStyleOptionTabBarBase::selectedTabRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('selectedTabRect', value, QRect)
    #  writes the data member QRect QStyleOptionTabBarBase::selectedTabRect
    self.uglySide.call(
        'ritual_set_22QStyleOptionTabBarBase15selectedTabRect',
        self._valueOf(value),
    )

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionTabBarBase::documentMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QStyleOptionTabBarBase::documentMode
    self.uglySide.call(
        'ritual_set_22QStyleOptionTabBarBase12documentMode', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionTabBarBase:
    """
    Gives a new QStyleOptionTabBarBase made by Qt's copy constructor: a C++
    QStyleOptionTabBarBase of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionTabBarBase(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionTabBarBase:
    """As '__copy__': C++ copies a QStyleOptionTabBarBase whole."""
    return QStyleOptionTabBarBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTabBarBase::QStyleOptionTabBarBase()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabbarbase.html#QStyleOptionTabBarBase
    """
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase()
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionTabBarBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionTabBarBase) -> None:
    """
    Calls Qt's 'QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
    QStyleOptionTabBarBase &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabbarbase.html#QStyleOptionTabBarBase

    Parameters
    ----------

    other : QStyleOptionTabBarBase
      Passed on as a value: Qt reads the C++ QStyleOptionTabBarBase, which
      stays Python's own.
    """
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
    #      QStyleOptionTabBarBase &other)
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionTabBarBaseC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptiontabbarbase.html#QStyleOptionTabBarBase

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)
    self._noteCreation(QStyleOptionTabBarBase, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QStyleOptionTabBarBaseC1Ei', version,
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
