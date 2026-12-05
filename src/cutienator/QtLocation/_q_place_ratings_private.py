"""
QPlaceRatingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceratings_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceRatingsPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QPlaceRatingsPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceRatingsPrivate: a plain Python object standing
  in front of one C++ QPlaceRatingsPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceRatingsPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceRatingsPrivate around as a copy, so every C++
  QPlaceRatingsPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceRatingsPrivate that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', 'isEmpty'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceRatingsPrivate that Python can read are attributes, 3 in all:
  'average', 'maximum', 'count'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceRatingsPrivate::~QPlaceRatingsPrivate()': the destructor:
    Python removes its C++ QPlaceRatingsPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlaceRatingsPrivate is created at the first use, not by
    'QPlaceRatingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceRatingsPrivate back gives a copy the ritual
    made for Python, in a new cute QPlaceRatingsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceRatingsPrivate'

  #  Qt's '~QPlaceRatingsPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaceRatingsPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPlaceRatingsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceRatingsPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  average = Field()
  maximum = Field()
  count = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @average.GET
  def _getAverage(self) -> float:
    """
    Reads Qt's data member 'qreal QPlaceRatingsPrivate::average'.
    """
    #  reads the data member qreal QPlaceRatingsPrivate::average
    return self.uglySide.call('ritual_get_20QPlaceRatingsPrivate7average')

  @maximum.GET
  def _getMaximum(self) -> float:
    """
    Reads Qt's data member 'qreal QPlaceRatingsPrivate::maximum'.
    """
    #  reads the data member qreal QPlaceRatingsPrivate::maximum
    return self.uglySide.call('ritual_get_20QPlaceRatingsPrivate7maximum')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QPlaceRatingsPrivate::count'.
    """
    #  reads the data member int QPlaceRatingsPrivate::count
    return self.uglySide.call('ritual_get_20QPlaceRatingsPrivate5count')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPlaceRatingsPrivate::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceratingsprivate.html#isEmpty
    """
    #  bool QPlaceRatingsPrivate::isEmpty() const
    return self.uglySide.call('ritual_ZNK20QPlaceRatingsPrivate7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @average.SET
  def _setAverage(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPlaceRatingsPrivate::average'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('average', value, int, float)
    #  writes the data member qreal QPlaceRatingsPrivate::average
    self.uglySide.call('ritual_set_20QPlaceRatingsPrivate7average', value)

  @maximum.SET
  def _setMaximum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPlaceRatingsPrivate::maximum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximum', value, int, float)
    #  writes the data member qreal QPlaceRatingsPrivate::maximum
    self.uglySide.call('ritual_set_20QPlaceRatingsPrivate7maximum', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlaceRatingsPrivate::count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QPlaceRatingsPrivate::count
    self.uglySide.call('ritual_set_20QPlaceRatingsPrivate5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceRatingsPrivate:
    """
    Gives a new QPlaceRatingsPrivate made by Qt's copy constructor: a C++
    QPlaceRatingsPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceRatingsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceRatingsPrivate:
    """As '__copy__': C++ copies a QPlaceRatingsPrivate whole."""
    return QPlaceRatingsPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceRatingsPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceRatingsPrivate::operator==(const
    QPlaceRatingsPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceratingsprivate.html#operator==

    Parameters
    ----------

    other : QPlaceRatingsPrivate
      Passed on as a value: Qt reads the C++ QPlaceRatingsPrivate, which
      stays Python's own.
    """
    #  bool QPlaceRatingsPrivate::operator==(const QPlaceRatingsPrivate
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK20QPlaceRatingsPrivateeqERKS_', self._valueOf(other),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceRatingsPrivate::QPlaceRatingsPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceratingsprivate.html#QPlaceRatingsPrivate
    """
    #  QPlaceRatingsPrivate::QPlaceRatingsPrivate()
    self._noteCreation(QPlaceRatingsPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QPlaceRatingsPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceRatingsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceRatingsPrivate::QPlaceRatingsPrivate(const QPlaceRatingsPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceratingsprivate.html#QPlaceRatingsPrivate

    Parameters
    ----------

    other : QPlaceRatingsPrivate
      Passed on as a value: Qt reads the C++ QPlaceRatingsPrivate, which
      stays Python's own.
    """
    #  QPlaceRatingsPrivate::QPlaceRatingsPrivate(const QPlaceRatingsPrivate
    #      &other)
    self._noteCreation(QPlaceRatingsPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QPlaceRatingsPrivateC1ERKS_',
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
