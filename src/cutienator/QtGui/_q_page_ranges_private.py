"""
QPageRangesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpageranges_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPageRangesPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QPageRanges


class QPageRangesPrivate(QSharedData):
  """
  The cute side of Qt's QPageRangesPrivate: a plain Python object standing in
  front of one C++ QPageRangesPrivate.

  It is built on the cute 'QSharedData', as Qt's QPageRangesPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QPageRangesPrivate around as a copy, so every C++
  QPageRangesPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPageRangesPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'mergeIntervals'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPageRangesPrivate that Python can read are attributes, 1 in all:
  'intervals'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPageRangesPrivate::~QPageRangesPrivate()': the destructor: Python
    removes its C++ QPageRangesPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPageRangesPrivate is created at the first use, not by
    'QPageRangesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPageRangesPrivate back gives a copy the ritual made
    for Python, in a new cute QPageRangesPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPageRangesPrivate'

  #  Qt's '~QPageRangesPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPageRangesPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QPageRangesPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPageRangesPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  intervals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @intervals.GET
  def _getIntervals(self) -> QList[QPageRanges.Range]:
    """
    Reads Qt's data member 'QList<QPageRanges::Range>
    QPageRangesPrivate::intervals' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPageRangesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPageRanges::Range>
    #      QPageRangesPrivate::intervals
    address = self.uglySide.call('ritual_get_18QPageRangesPrivate9intervals')
    return QList[QPageRanges.Range]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @intervals.SET
  def _setIntervals(self, value: QList[QPageRanges.Range]) -> None:
    """
    Writes Qt's data member 'QList<QPageRanges::Range>
    QPageRangesPrivate::intervals'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPageRanges.Range](value)
    if not isinstance(value, QList[QPageRanges.Range]):
      raise TypeException('intervals', value, QList[QPageRanges.Range])
    #  writes the data member QList<QPageRanges::Range>
    #      QPageRangesPrivate::intervals
    self.uglySide.call(
        'ritual_set_18QPageRangesPrivate9intervals', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPageRangesPrivate:
    """
    Gives a new QPageRangesPrivate made by Qt's copy constructor: a C++
    QPageRangesPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPageRangesPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPageRangesPrivate:
    """As '__copy__': C++ copies a QPageRangesPrivate whole."""
    return QPageRangesPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPageRangesPrivate::QPageRangesPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagerangesprivate.html#QPageRangesPrivate
    """
    #  QPageRangesPrivate::QPageRangesPrivate()
    self._noteCreation(QPageRangesPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QPageRangesPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPageRangesPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPageRangesPrivate::QPageRangesPrivate(const QPageRangesPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagerangesprivate.html#QPageRangesPrivate

    Parameters
    ----------

    other : QPageRangesPrivate
      Passed on as a value: Qt reads the C++ QPageRangesPrivate, which stays
      Python's own.
    """
    #  QPageRangesPrivate::QPageRangesPrivate(const QPageRangesPrivate
    #      &other)
    self._noteCreation(QPageRangesPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QPageRangesPrivateC1ERKS_',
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

  def mergeIntervals(self) -> None:
    """
    Calls Qt's 'void QPageRangesPrivate::mergeIntervals()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpagerangesprivate.html#mergeIntervals
    """
    #  void QPageRangesPrivate::mergeIntervals()
    self.uglySide.call('ritual_ZN18QPageRangesPrivate14mergeIntervalsEv')
