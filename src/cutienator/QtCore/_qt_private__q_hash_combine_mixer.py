"""
QtPrivate::QHashCombineMixer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qhashfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QHashCombineMixer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QHashCombineMixer: a plain Python object
  standing in front of one C++ QtPrivate::QHashCombineMixer.

  C++ hands a QtPrivate::QHashCombineMixer around as a copy, so every C++
  QtPrivate::QHashCombineMixer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QHashCombineMixer that has a ritual and
  that Python can call so far, 1 name in all: '__call__'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QHashCombineMixer::~QHashCombineMixer()': the
    destructor: Python removes its C++ QtPrivate::QHashCombineMixer by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QHashCombineMixer is created at the first use, not by
    'QtPrivate::QHashCombineMixer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QHashCombineMixer back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QHashCombineMixer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QHashCombineMixer'

  #  Qt's '~QtPrivate::QHashCombineMixer()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QHashCombineMixer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate17QHashCombineMixerD1Ev'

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

  def __copy__(self) -> QHashCombineMixer:
    """
    Gives a new QtPrivate::QHashCombineMixer made by Qt's copy constructor: a
    C++ QtPrivate::QHashCombineMixer of its own, which Python owns, holding
    what this one holds.
    """
    return QHashCombineMixer(self)

  def __deepcopy__(self, memo: dict) -> QHashCombineMixer:
    """As '__copy__': C++ copies a QtPrivate::QHashCombineMixer whole."""
    return QHashCombineMixer(self)

  @overload(int, int)
  def __call__(self, result: int, hash: int) -> int:
    """
    Calls Qt's 'result_type
    QtPrivate::QHashCombineMixer::operator()(result_type result, result_type
    hash) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qhashcombinemixer.html#operator()

    Parameters
    ----------

    result : int
      Passed on as it is.

    hash : int
      Passed on as it is.
    """
    #  result_type QtPrivate::QHashCombineMixer::operator()(result_type
    #      result, result_type hash) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate17QHashCombineMixerclEmm', result, hash,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QHashCombineMixer::QHashCombineMixer()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qhashcombinemixer.html#QHashCombineMixer
    """
    #  QtPrivate::QHashCombineMixer::QHashCombineMixer()
    self._noteCreation(QHashCombineMixer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate17QHashCombineMixerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHashCombineMixer) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QHashCombineMixer::QHashCombineMixer(const
    QtPrivate::QHashCombineMixer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qhashcombinemixer.html#QHashCombineMixer

    Parameters
    ----------

    other : QHashCombineMixer
      Passed on as a value: Qt reads the C++ QtPrivate::QHashCombineMixer,
      which stays Python's own.
    """
    #  QtPrivate::QHashCombineMixer::QHashCombineMixer(const
    #      QtPrivate::QHashCombineMixer &other)
    self._noteCreation(QHashCombineMixer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate17QHashCombineMixerC1ERKS0_',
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
