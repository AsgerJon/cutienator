"""
QQC2::QStyleOptionToolBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionToolBox to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class QStyleOptionToolBox(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionToolBox: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionToolBox.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionToolBox is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionToolBox around as a copy, so every C++
  QQC2::QStyleOptionToolBox behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionToolBox yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionToolBox that Python can read are attributes, 4 in all:
  'text', 'icon', 'position', 'selectedPosition'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionToolBox &QQC2::QStyleOptionToolBox::operator=(const
    QStyleOptionToolBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionToolBox::~QStyleOptionToolBox()': the destructor:
    Python removes its C++ QQC2::QStyleOptionToolBox by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionToolBox is created at the first use, not by
    'QQC2::QStyleOptionToolBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionToolBox back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionToolBox.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionToolBox, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SelectedPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBox::SelectedPosition' of Qt, with the 3
    names Qt gives in it.
    """

    NotAdjacent = Kee[int](0)
    NextIsSelected = Kee[int](1)
    PreviousIsSelected = Kee[int](2)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBox::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](7)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBox::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
    """

    Version = Kee[int](2)

  class TabPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionToolBox::TabPosition' of Qt, with the 4 names
    Qt gives in it.
    """

    Beginning = Kee[int](0)
    Middle = Kee[int](1)
    End = Kee[int](2)
    OnlyOneTab = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionToolBox'

  #  What C++ makes a QQC2::QStyleOptionToolBox of, unasked, where a
  #  QQC2::QStyleOptionToolBox is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionToolBox is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionToolBox()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionToolBox behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC219QStyleOptionToolBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionToolBox, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  text = Field()
  icon = Field()
  position = Field()
  selectedPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionToolBox::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionToolBox::text
    return self.uglySide.call('ritual_get_4QQC219QStyleOptionToolBox4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionToolBox::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionToolBox. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionToolBox::icon
    address = self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBox4icon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> TabPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolBox::TabPosition
    QQC2::QStyleOptionToolBox::position'.
    """
    #  reads the data member TabPosition QQC2::QStyleOptionToolBox::position
    return QStyleOptionToolBox.TabPosition(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBox8position',
    ))

  @selectedPosition.GET
  def _getSelectedPosition(self) -> SelectedPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionToolBox::SelectedPosition
    QQC2::QStyleOptionToolBox::selectedPosition'.
    """
    #  reads the data member SelectedPosition
    #      QQC2::QStyleOptionToolBox::selectedPosition
    return QStyleOptionToolBox.SelectedPosition(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionToolBox16selectedPosition',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionToolBox::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionToolBox::text
    self.uglySide.call('ritual_set_4QQC219QStyleOptionToolBox4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionToolBox::icon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionToolBox::icon
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBox4icon', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: TabPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolBox::TabPosition
    QQC2::QStyleOptionToolBox::position'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBox.TabPosition):
      raise TypeException('position', value, QStyleOptionToolBox.TabPosition)
    #  writes the data member TabPosition QQC2::QStyleOptionToolBox::position
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBox8position', value.value,
    )

  @selectedPosition.SET
  def _setSelectedPosition(self, value: SelectedPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionToolBox::SelectedPosition
    QQC2::QStyleOptionToolBox::selectedPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionToolBox.SelectedPosition):
      raise TypeException(
          'selectedPosition', value, QStyleOptionToolBox.SelectedPosition)
    #  writes the data member SelectedPosition
    #      QQC2::QStyleOptionToolBox::selectedPosition
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionToolBox16selectedPosition',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionToolBox:
    """
    Gives a new QQC2::QStyleOptionToolBox made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionToolBox of its own, which Python owns, holding what
    this one holds.
    """
    return QStyleOptionToolBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionToolBox:
    """As '__copy__': C++ copies a QQC2::QStyleOptionToolBox whole."""
    return QStyleOptionToolBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBox::QStyleOptionToolBox()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbox.html#QStyleOptionToolBox
    """
    #  QQC2::QStyleOptionToolBox::QStyleOptionToolBox()
    self._noteCreation(QStyleOptionToolBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionToolBox) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBox::QStyleOptionToolBox(const QStyleOptionToolBox
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbox.html#QStyleOptionToolBox

    Parameters
    ----------

    other : QStyleOptionToolBox
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionToolBox, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionToolBox::QStyleOptionToolBox(const
    #      QStyleOptionToolBox &other)
    self._noteCreation(QStyleOptionToolBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBoxC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionToolBox::QStyleOptionToolBox(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptiontoolbox.html#QStyleOptionToolBox

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionToolBox::QStyleOptionToolBox(int version)
    self._noteCreation(QStyleOptionToolBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionToolBoxC1Ei',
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
