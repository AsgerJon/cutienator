"""
QSGGradientCacheKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGGradientCacheKey to be private: it declares the class in a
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
from ..QtGui import QGradient


class QSGGradientCacheKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGGradientCacheKey: a plain Python object standing
  in front of one C++ QSGGradientCacheKey.

  C++ hands a QSGGradientCacheKey around as a copy, so every C++
  QSGGradientCacheKey behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGGradientCacheKey that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGGradientCacheKey that Python can read are attributes, 1 in all:
  'spread'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGradientCacheKey::QSGGradientCacheKey(const QGradientStops
    &stops, QGradient::Spread spread)': names 'QGradientStops', which has no
    cute class yet.
  - Qt's 'QSGGradientCacheKey::~QSGGradientCacheKey()': the destructor:
    Python removes its C++ QSGGradientCacheKey by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGGradientCacheKey is created at the first use, not by
    'QSGGradientCacheKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGGradientCacheKey back gives a copy the ritual made
    for Python, in a new cute QSGGradientCacheKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGradientCacheKey'

  #  Qt's '~QSGGradientCacheKey()'. Naming it makes this a value class:
  #  Python owns every C++ QSGGradientCacheKey behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSGGradientCacheKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGGradientCacheKey, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  spread = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spread.GET
  def _getSpread(self) -> QGradient.Spread:
    """
    Reads Qt's data member 'QGradient::Spread QSGGradientCacheKey::spread'.
    """
    #  reads the data member QGradient::Spread QSGGradientCacheKey::spread
    return QGradient.Spread(self.uglySide.call(
        'ritual_get_19QSGGradientCacheKey6spread',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spread.SET
  def _setSpread(self, value: QGradient.Spread) -> None:
    """
    Writes Qt's data member 'QGradient::Spread QSGGradientCacheKey::spread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGradient.Spread):
      raise TypeException('spread', value, QGradient.Spread)
    #  writes the data member QGradient::Spread QSGGradientCacheKey::spread
    self.uglySide.call(
        'ritual_set_19QSGGradientCacheKey6spread', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGGradientCacheKey:
    """
    Gives a new QSGGradientCacheKey made by Qt's copy constructor: a C++
    QSGGradientCacheKey of its own, which Python owns, holding what this one
    holds.
    """
    return QSGGradientCacheKey(self)

  def __deepcopy__(self, memo: dict) -> QSGGradientCacheKey:
    """As '__copy__': C++ copies a QSGGradientCacheKey whole."""
    return QSGGradientCacheKey(self)

  @overload(THIS)
  def __eq__(self, other: QSGGradientCacheKey) -> bool:
    """
    Calls Qt's 'bool QSGGradientCacheKey::operator==(const
    QSGGradientCacheKey &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggradientcachekey.html#operator==

    Parameters
    ----------

    other : QSGGradientCacheKey
      Passed on as a value: Qt reads the C++ QSGGradientCacheKey, which stays
      Python's own.
    """
    #  bool QSGGradientCacheKey::operator==(const QSGGradientCacheKey &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QSGGradientCacheKeyeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSGGradientCacheKey) -> None:
    """
    Notes what was given, for Qt's
    'QSGGradientCacheKey::QSGGradientCacheKey(const QSGGradientCacheKey
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggradientcachekey.html#QSGGradientCacheKey

    Parameters
    ----------

    other : QSGGradientCacheKey
      Passed on as a value: Qt reads the C++ QSGGradientCacheKey, which stays
      Python's own.
    """
    #  QSGGradientCacheKey::QSGGradientCacheKey(const QSGGradientCacheKey
    #      &other)
    self._noteCreation(QSGGradientCacheKey, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QSGGradientCacheKeyC1ERKS_',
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
