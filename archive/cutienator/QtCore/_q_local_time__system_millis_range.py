"""
QLocalTime::SystemMillisRange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qlocaltime_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QLocalTime::SystemMillisRange to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class SystemMillisRange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLocalTime::SystemMillisRange: a plain Python object
  standing in front of one C++ QLocalTime::SystemMillisRange.

  C++ hands a QLocalTime::SystemMillisRange around as a copy, so every C++
  QLocalTime::SystemMillisRange behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QLocalTime::SystemMillisRange yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QLocalTime::SystemMillisRange that Python can read are attributes, 4 in
  all: 'min', 'max', 'minClip', 'maxClip'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLocalTime::SystemMillisRange::~SystemMillisRange()': the
    destructor: Python removes its C++ QLocalTime::SystemMillisRange by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QLocalTime::SystemMillisRange is created at the first use, not by
    'QLocalTime::SystemMillisRange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLocalTime::SystemMillisRange back gives a copy the
    ritual made for Python, in a new cute QLocalTime::SystemMillisRange.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLocalTime::SystemMillisRange'

  #  Qt's '~QLocalTime::SystemMillisRange()'. Naming it makes this a value
  #  class: Python owns every C++ QLocalTime::SystemMillisRange behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QLocalTime17SystemMillisRangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLocalTime::SystemMillisRange, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  min = Field()
  max = Field()
  minClip = Field()
  maxClip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @min.GET
  def _getMin(self) -> int:
    """
    Reads Qt's data member 'qint64 QLocalTime::SystemMillisRange::min'.
    """
    #  reads the data member qint64 QLocalTime::SystemMillisRange::min
    return self.uglySide.call(
        'ritual_get_10QLocalTime17SystemMillisRange3min',
    )

  @max.GET
  def _getMax(self) -> int:
    """
    Reads Qt's data member 'qint64 QLocalTime::SystemMillisRange::max'.
    """
    #  reads the data member qint64 QLocalTime::SystemMillisRange::max
    return self.uglySide.call(
        'ritual_get_10QLocalTime17SystemMillisRange3max',
    )

  @minClip.GET
  def _getMinClip(self) -> bool:
    """
    Reads Qt's data member 'bool QLocalTime::SystemMillisRange::minClip'.
    """
    #  reads the data member bool QLocalTime::SystemMillisRange::minClip
    return self.uglySide.call(
        'ritual_get_10QLocalTime17SystemMillisRange7minClip',
    )

  @maxClip.GET
  def _getMaxClip(self) -> bool:
    """
    Reads Qt's data member 'bool QLocalTime::SystemMillisRange::maxClip'.
    """
    #  reads the data member bool QLocalTime::SystemMillisRange::maxClip
    return self.uglySide.call(
        'ritual_get_10QLocalTime17SystemMillisRange7maxClip',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @min.SET
  def _setMin(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QLocalTime::SystemMillisRange::min'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('min', value, int)
    #  writes the data member qint64 QLocalTime::SystemMillisRange::min
    self.uglySide.call(
        'ritual_set_10QLocalTime17SystemMillisRange3min', value,
    )

  @max.SET
  def _setMax(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QLocalTime::SystemMillisRange::max'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('max', value, int)
    #  writes the data member qint64 QLocalTime::SystemMillisRange::max
    self.uglySide.call(
        'ritual_set_10QLocalTime17SystemMillisRange3max', value,
    )

  @minClip.SET
  def _setMinClip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLocalTime::SystemMillisRange::minClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('minClip', value, bool)
    #  writes the data member bool QLocalTime::SystemMillisRange::minClip
    self.uglySide.call(
        'ritual_set_10QLocalTime17SystemMillisRange7minClip', value,
    )

  @maxClip.SET
  def _setMaxClip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLocalTime::SystemMillisRange::maxClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('maxClip', value, bool)
    #  writes the data member bool QLocalTime::SystemMillisRange::maxClip
    self.uglySide.call(
        'ritual_set_10QLocalTime17SystemMillisRange7maxClip', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SystemMillisRange:
    """
    Gives a new QLocalTime::SystemMillisRange made by Qt's copy constructor:
    a C++ QLocalTime::SystemMillisRange of its own, which Python owns,
    holding what this one holds.
    """
    return SystemMillisRange(self)

  def __deepcopy__(self, memo: dict) -> SystemMillisRange:
    """As '__copy__': C++ copies a QLocalTime::SystemMillisRange whole."""
    return SystemMillisRange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLocalTime::SystemMillisRange::SystemMillisRange()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaltime-systemmillisrange.html
    """
    #  QLocalTime::SystemMillisRange::SystemMillisRange()
    self._noteCreation(SystemMillisRange, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QLocalTime17SystemMillisRangeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SystemMillisRange) -> None:
    """
    Notes what was given, for Qt's
    'QLocalTime::SystemMillisRange::SystemMillisRange(const
    QLocalTime::SystemMillisRange &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaltime-systemmillisrange.html

    Parameters
    ----------

    other : SystemMillisRange
      Passed on as a value: Qt reads the C++ QLocalTime::SystemMillisRange,
      which stays Python's own.
    """
    #  QLocalTime::SystemMillisRange::SystemMillisRange(const
    #      QLocalTime::SystemMillisRange &other)
    self._noteCreation(SystemMillisRange, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QLocalTime17SystemMillisRangeC1ERKS0_',
        self._valueOf(other),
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
