"""
QStyleOptionHeaderV2 binding of the Qt C++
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
from . import QStyleOptionHeader


class QStyleOptionHeaderV2(QStyleOptionHeader):
  """
  The cute side of Qt's QStyleOptionHeaderV2: a plain Python object standing
  in front of one C++ QStyleOptionHeaderV2.

  It is built on the cute 'QStyleOptionHeader', as Qt's QStyleOptionHeaderV2
  is built on Qt's QStyleOptionHeader, and has everything that class has.

  C++ hands a QStyleOptionHeaderV2 around as a copy, so every C++
  QStyleOptionHeaderV2 behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionHeaderV2 yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionHeaderV2
  that Python can read are attributes, 3 in all: 'textElideMode',
  'isSectionDragTarget', 'unused'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionHeaderV2 &QStyleOptionHeaderV2::operator=(const
    QStyleOptionHeaderV2 &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionHeaderV2::~QStyleOptionHeaderV2()': the destructor:
    Python removes its C++ QStyleOptionHeaderV2 by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionHeaderV2 is created by 'QStyleOptionHeaderV2(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionHeaderV2 back gives a copy the ritual
    made for Python, in a new cute QStyleOptionHeaderV2.
  """

  #  The enums Qt writes inside QStyleOptionHeaderV2, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionHeaderV2::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](8)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionHeaderV2::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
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
  __qt_class__ = 'QStyleOptionHeaderV2'

  #  What C++ makes a QStyleOptionHeaderV2 of, unasked, where a
  #  QStyleOptionHeaderV2 is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionHeaderV2 is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionHeaderV2()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionHeaderV2 behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleOptionHeaderV2D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionHeaderV2, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  textElideMode = Field()
  isSectionDragTarget = Field()
  unused = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textElideMode.GET
  def _getTextElideMode(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode
    QStyleOptionHeaderV2::textElideMode'.
    """
    #  reads the data member Qt::TextElideMode
    #      QStyleOptionHeaderV2::textElideMode
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_20QStyleOptionHeaderV213textElideMode',
    ))

  @isSectionDragTarget.GET
  def _getIsSectionDragTarget(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionHeaderV2::isSectionDragTarget'.
    """
    #  reads the data member bool QStyleOptionHeaderV2::isSectionDragTarget
    return self.uglySide.call(
        'ritual_get_20QStyleOptionHeaderV219isSectionDragTarget',
    )

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionHeaderV2::unused'.
    """
    #  reads the data member int QStyleOptionHeaderV2::unused
    return self.uglySide.call('ritual_get_20QStyleOptionHeaderV26unused')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textElideMode.SET
  def _setTextElideMode(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode
    QStyleOptionHeaderV2::textElideMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('textElideMode', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode
    #      QStyleOptionHeaderV2::textElideMode
    self.uglySide.call(
        'ritual_set_20QStyleOptionHeaderV213textElideMode', value.value,
    )

  @isSectionDragTarget.SET
  def _setIsSectionDragTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionHeaderV2::isSectionDragTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSectionDragTarget', value, bool)
    #  writes the data member bool QStyleOptionHeaderV2::isSectionDragTarget
    self.uglySide.call(
        'ritual_set_20QStyleOptionHeaderV219isSectionDragTarget', value,
    )

  @unused.SET
  def _setUnused(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionHeaderV2::unused'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unused', value, int)
    #  writes the data member int QStyleOptionHeaderV2::unused
    self.uglySide.call('ritual_set_20QStyleOptionHeaderV26unused', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionHeaderV2:
    """
    Gives a new QStyleOptionHeaderV2 made by Qt's copy constructor: a C++
    QStyleOptionHeaderV2 of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionHeaderV2(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionHeaderV2:
    """As '__copy__': C++ copies a QStyleOptionHeaderV2 whole."""
    return QStyleOptionHeaderV2(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionHeaderV2::QStyleOptionHeaderV2()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheaderv2.html#QStyleOptionHeaderV2
    """
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2()
    self._noteCreation(QStyleOptionHeaderV2, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionHeaderV2C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionHeaderV2) -> None:
    """
    Calls Qt's 'QStyleOptionHeaderV2::QStyleOptionHeaderV2(const
    QStyleOptionHeaderV2 &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheaderv2.html#QStyleOptionHeaderV2

    Parameters
    ----------

    other : QStyleOptionHeaderV2
      Passed on as a value: Qt reads the C++ QStyleOptionHeaderV2, which
      stays Python's own.
    """
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2(const QStyleOptionHeaderV2
    #      &other)
    self._noteCreation(QStyleOptionHeaderV2, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionHeaderV2C1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionHeaderV2::QStyleOptionHeaderV2(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionheaderv2.html#QStyleOptionHeaderV2

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionHeaderV2::QStyleOptionHeaderV2(int version)
    self._noteCreation(QStyleOptionHeaderV2, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionHeaderV2C1Ei', version,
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
