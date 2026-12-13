"""
QStyleOptionFocusRect binding of the Qt C++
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


class QStyleOptionFocusRect(QStyleOption):
  """
  The cute side of Qt's QStyleOptionFocusRect: a plain Python object standing
  in front of one C++ QStyleOptionFocusRect.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionFocusRect is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionFocusRect around as a copy, so every C++
  QStyleOptionFocusRect behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionFocusRect yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionFocusRect
  that Python can read are attributes, 1 in all: 'backgroundColor'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionFocusRect &QStyleOptionFocusRect::operator=(const
    QStyleOptionFocusRect &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionFocusRect::~QStyleOptionFocusRect()': the destructor:
    Python removes its C++ QStyleOptionFocusRect by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionFocusRect is created by 'QStyleOptionFocusRect(...)'
    at once where it is handed a cute object, a list, a map or memory, which
    Qt reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionFocusRect back gives a copy the ritual
    made for Python, in a new cute QStyleOptionFocusRect.
  """

  #  The enums Qt writes inside QStyleOptionFocusRect, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionFocusRect::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](1)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionFocusRect::StyleOptionVersion' of Qt, with the 1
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
  __qt_class__ = 'QStyleOptionFocusRect'

  #  What C++ makes a QStyleOptionFocusRect of, unasked, where a
  #  QStyleOptionFocusRect is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionFocusRect is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionFocusRect()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionFocusRect behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QStyleOptionFocusRectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionFocusRect, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  backgroundColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backgroundColor.GET
  def _getBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QStyleOptionFocusRect::backgroundColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QStyleOptionFocusRect. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QStyleOptionFocusRect::backgroundColor
    address = self.uglySide.call(
        'ritual_get_21QStyleOptionFocusRect15backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backgroundColor.SET
  def _setBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QStyleOptionFocusRect::backgroundColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('backgroundColor', value, QColor)
    #  writes the data member QColor QStyleOptionFocusRect::backgroundColor
    self.uglySide.call(
        'ritual_set_21QStyleOptionFocusRect15backgroundColor',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionFocusRect:
    """
    Gives a new QStyleOptionFocusRect made by Qt's copy constructor: a C++
    QStyleOptionFocusRect of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionFocusRect(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionFocusRect:
    """As '__copy__': C++ copies a QStyleOptionFocusRect whole."""
    return QStyleOptionFocusRect(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionFocusRect::QStyleOptionFocusRect()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionfocusrect.html#QStyleOptionFocusRect
    """
    #  QStyleOptionFocusRect::QStyleOptionFocusRect()
    self._noteCreation(QStyleOptionFocusRect, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QStyleOptionFocusRectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionFocusRect) -> None:
    """
    Calls Qt's 'QStyleOptionFocusRect::QStyleOptionFocusRect(const
    QStyleOptionFocusRect &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionfocusrect.html#QStyleOptionFocusRect

    Parameters
    ----------

    other : QStyleOptionFocusRect
      Passed on as a value: Qt reads the C++ QStyleOptionFocusRect, which
      stays Python's own.
    """
    #  QStyleOptionFocusRect::QStyleOptionFocusRect(const
    #      QStyleOptionFocusRect &other)
    self._noteCreation(QStyleOptionFocusRect, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QStyleOptionFocusRectC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionFocusRect::QStyleOptionFocusRect(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionfocusrect.html#QStyleOptionFocusRect

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionFocusRect::QStyleOptionFocusRect(int version)
    self._noteCreation(QStyleOptionFocusRect, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QStyleOptionFocusRectC1Ei', version,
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
