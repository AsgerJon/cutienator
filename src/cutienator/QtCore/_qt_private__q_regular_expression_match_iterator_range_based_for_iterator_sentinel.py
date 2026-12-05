"""
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qregularexpression.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's
  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel: a
  plain Python object standing in front of one C++
  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel.

  C++ hands a
  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
  around as a copy, so every C++
  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's
  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
  yet. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::
    QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
    ~QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()': the
    destructor: Python removes its C++
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    is created at the first use, not by
    'QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(
    ...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    back gives a copy the ritual made for Python, in a new cute
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel'

  #  Qt's
  #  '~QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()'.
  #  Naming it makes this a value class: Python owns every C++
  #  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel:
    """
    Gives a new
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    made by Qt's copy constructor: a C++
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    of its own, which Python owns, holding what this one holds.
    """
    return QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(self)

  def __deepcopy__(self, memo: dict) -> QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel:
    """As '__copy__': C++ copies a QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel whole."""
    return QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::
    QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
    QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qregularexpressionmatchiteratorrangebasedforiteratorsentinel.html
    """
    #  QtPrivate::
    #      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
    #      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()
    self._noteCreation(
        QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel,
        lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBased'
            'ForIteratorSentinelC1Ev',
        ))

  @overload(THIS)
  def __init__(
      self,
      other: QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel,
  ) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::
    QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
    QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(const
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qregularexpressionmatchiteratorrangebasedforiteratorsentinel.html

    Parameters
    ----------

    other : QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
      Passed on as a value: Qt reads the C++
      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel,
      which stays Python's own.
    """
    #  QtPrivate::
    #      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
    #      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(const
    #      QtPrivate::
    #      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
    #      &other)
    self._noteCreation(
        QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel,
        lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBased'
            'ForIteratorSentinelC1ERKS0_',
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
