"""
QtParseTimeZone::ParsedZone binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtparsetimezone_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QtParseTimeZone::ParsedZone to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDateTime, QDateTimePrivate, QtParseCommon


class ParsedZone(QtParseCommon.ParsedText):
  """
  The cute side of Qt's QtParseTimeZone::ParsedZone: a plain Python object
  standing in front of one C++ QtParseTimeZone::ParsedZone.

  It is built on the cute 'QtParseCommon::ParsedText', as Qt's
  QtParseTimeZone::ParsedZone is built on Qt's QtParseCommon::ParsedText, and
  has everything that class has.

  C++ hands a QtParseTimeZone::ParsedZone around as a copy, so every C++
  QtParseTimeZone::ParsedZone behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtParseTimeZone::ParsedZone that has a ritual and
  that Python can call so far, 1 name in all: 'resolveType'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtParseTimeZone::ParsedZone that Python can read are attributes, 2 in all:
  'zone', 'timeType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtParseTimeZone::ParsedZone::~ParsedZone()': the destructor: Python
    removes its C++ QtParseTimeZone::ParsedZone by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtParseTimeZone::ParsedZone is created at the first use, not by
    'QtParseTimeZone::ParsedZone(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtParseTimeZone::ParsedZone back gives a copy the
    ritual made for Python, in a new cute QtParseTimeZone::ParsedZone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtParseTimeZone::ParsedZone'

  #  Qt's '~QtParseTimeZone::ParsedZone()'. Naming it makes this a value
  #  class: Python owns every C++ QtParseTimeZone::ParsedZone behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN15QtParseTimeZone10ParsedZoneD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtParseTimeZone::ParsedZone, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  zone = Field()
  timeType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @zone.GET
  def _getZone(self) -> QTimeZone:
    """
    Reads Qt's data member 'QTimeZone QtParseTimeZone::ParsedZone::zone' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtParseTimeZone::ParsedZone. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTimeZone QtParseTimeZone::ParsedZone::zone
    address = self.uglySide.call(
        'ritual_get_15QtParseTimeZone10ParsedZone4zone',
    )
    from . import QTimeZone
    return QTimeZone._cuteInside(address, self)

  @timeType.GET
  def _getTimeType(self) -> QDateTimePrivate.DaylightStatus:
    """
    Reads Qt's data member 'QDateTimePrivate::DaylightStatus
    QtParseTimeZone::ParsedZone::timeType'.
    """
    #  reads the data member QDateTimePrivate::DaylightStatus
    #      QtParseTimeZone::ParsedZone::timeType
    return QDateTimePrivate.DaylightStatus(self.uglySide.call(
        'ritual_get_15QtParseTimeZone10ParsedZone8timeType',
    ))

  def resolveType(self) -> QDateTime.TransitionResolution:
    """
    Calls Qt's 'QDateTime::TransitionResolution
    QtParseTimeZone::ParsedZone::resolveType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetimezone-parsedzone.html#resolveType

    Returns
    -------

    QDateTime.TransitionResolution
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDateTime.TransitionResolution(number)' gives.
    """
    #  QDateTime::TransitionResolution
    #      QtParseTimeZone::ParsedZone::resolveType() const
    return QDateTime.TransitionResolution(self.uglySide.call(
        'ritual_ZNK15QtParseTimeZone10ParsedZone11resolveTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @zone.SET
  def _setZone(self, value: QTimeZone) -> None:
    """
    Writes Qt's data member 'QTimeZone QtParseTimeZone::ParsedZone::zone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTimeZone
    if not isinstance(value, QTimeZone):
      raise TypeException('zone', value, QTimeZone)
    #  writes the data member QTimeZone QtParseTimeZone::ParsedZone::zone
    self.uglySide.call(
        'ritual_set_15QtParseTimeZone10ParsedZone4zone',
        self._valueOf(value),
    )

  @timeType.SET
  def _setTimeType(self, value: QDateTimePrivate.DaylightStatus) -> None:
    """
    Writes Qt's data member 'QDateTimePrivate::DaylightStatus
    QtParseTimeZone::ParsedZone::timeType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDateTimePrivate.DaylightStatus):
      raise TypeException('timeType', value, QDateTimePrivate.DaylightStatus)
    #  writes the data member QDateTimePrivate::DaylightStatus
    #      QtParseTimeZone::ParsedZone::timeType
    self.uglySide.call(
        'ritual_set_15QtParseTimeZone10ParsedZone8timeType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParsedZone:
    """
    Gives a new QtParseTimeZone::ParsedZone made by Qt's copy constructor: a
    C++ QtParseTimeZone::ParsedZone of its own, which Python owns, holding
    what this one holds.
    """
    return ParsedZone(self)

  def __deepcopy__(self, memo: dict) -> ParsedZone:
    """As '__copy__': C++ copies a QtParseTimeZone::ParsedZone whole."""
    return ParsedZone(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtParseTimeZone::ParsedZone::ParsedZone()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetimezone-parsedzone.html#ParsedZone
    """
    #  QtParseTimeZone::ParsedZone::ParsedZone()
    self._noteCreation(ParsedZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtParseTimeZone10ParsedZoneC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ParsedZone) -> None:
    """
    Notes what was given, for Qt's
    'QtParseTimeZone::ParsedZone::ParsedZone(const
    QtParseTimeZone::ParsedZone &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtparsetimezone-parsedzone.html#ParsedZone

    Parameters
    ----------

    other : ParsedZone
      Passed on as a value: Qt reads the C++ QtParseTimeZone::ParsedZone,
      which stays Python's own.
    """
    #  QtParseTimeZone::ParsedZone::ParsedZone(const
    #      QtParseTimeZone::ParsedZone &other)
    self._noteCreation(ParsedZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QtParseTimeZone10ParsedZoneC1ERKS0_',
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
