"""
QPendingGeoPositionInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeapositioninfosource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPendingGeoPositionInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QPendingGeoPositionInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPendingGeoPositionInfo: a plain Python object
  standing in front of one C++ QPendingGeoPositionInfo.

  C++ hands a QPendingGeoPositionInfo around as a copy, so every C++
  QPendingGeoPositionInfo behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPendingGeoPositionInfo yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPendingGeoPositionInfo that Python can read are attributes, 2 in all:
  'info', 'hasFix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPendingGeoPositionInfo::~QPendingGeoPositionInfo()': the
    destructor: Python removes its C++ QPendingGeoPositionInfo by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QPendingGeoPositionInfo is created at the first use, not by
    'QPendingGeoPositionInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPendingGeoPositionInfo back gives a copy the ritual
    made for Python, in a new cute QPendingGeoPositionInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPendingGeoPositionInfo'

  #  Qt's '~QPendingGeoPositionInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QPendingGeoPositionInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QPendingGeoPositionInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPendingGeoPositionInfo, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  info = Field()
  hasFix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @info.GET
  def _getInfo(self) -> QGeoPositionInfo:
    """
    Reads Qt's data member 'QGeoPositionInfo QPendingGeoPositionInfo::info'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPendingGeoPositionInfo. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoPositionInfo QPendingGeoPositionInfo::info
    address = self.uglySide.call('ritual_get_23QPendingGeoPositionInfo4info')
    from . import QGeoPositionInfo
    return QGeoPositionInfo._cuteInside(address, self)

  @hasFix.GET
  def _getHasFix(self) -> bool:
    """
    Reads Qt's data member 'bool QPendingGeoPositionInfo::hasFix'.
    """
    #  reads the data member bool QPendingGeoPositionInfo::hasFix
    return self.uglySide.call('ritual_get_23QPendingGeoPositionInfo6hasFix')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @info.SET
  def _setInfo(self, value: QGeoPositionInfo) -> None:
    """
    Writes Qt's data member 'QGeoPositionInfo QPendingGeoPositionInfo::info'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoPositionInfo
    if not isinstance(value, QGeoPositionInfo):
      raise TypeException('info', value, QGeoPositionInfo)
    #  writes the data member QGeoPositionInfo QPendingGeoPositionInfo::info
    self.uglySide.call(
        'ritual_set_23QPendingGeoPositionInfo4info', self._valueOf(value),
    )

  @hasFix.SET
  def _setHasFix(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPendingGeoPositionInfo::hasFix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasFix', value, bool)
    #  writes the data member bool QPendingGeoPositionInfo::hasFix
    self.uglySide.call('ritual_set_23QPendingGeoPositionInfo6hasFix', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPendingGeoPositionInfo:
    """
    Gives a new QPendingGeoPositionInfo made by Qt's copy constructor: a C++
    QPendingGeoPositionInfo of its own, which Python owns, holding what this
    one holds.
    """
    return QPendingGeoPositionInfo(self)

  def __deepcopy__(self, memo: dict) -> QPendingGeoPositionInfo:
    """As '__copy__': C++ copies a QPendingGeoPositionInfo whole."""
    return QPendingGeoPositionInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPendingGeoPositionInfo::QPendingGeoPositionInfo()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpendinggeopositioninfo.html
    """
    #  QPendingGeoPositionInfo::QPendingGeoPositionInfo()
    self._noteCreation(QPendingGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QPendingGeoPositionInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPendingGeoPositionInfo) -> None:
    """
    Notes what was given, for Qt's
    'QPendingGeoPositionInfo::QPendingGeoPositionInfo(const
    QPendingGeoPositionInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpendinggeopositioninfo.html

    Parameters
    ----------

    other : QPendingGeoPositionInfo
      Passed on as a value: Qt reads the C++ QPendingGeoPositionInfo, which
      stays Python's own.
    """
    #  QPendingGeoPositionInfo::QPendingGeoPositionInfo(const
    #      QPendingGeoPositionInfo &other)
    self._noteCreation(QPendingGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QPendingGeoPositionInfoC1ERKS_',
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
