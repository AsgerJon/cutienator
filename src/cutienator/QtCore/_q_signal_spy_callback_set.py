"""
QSignalSpyCallbackSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSignalSpyCallbackSet to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSignalSpyCallbackSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSignalSpyCallbackSet: a plain Python object standing
  in front of one C++ QSignalSpyCallbackSet.

  C++ hands a QSignalSpyCallbackSet around as a copy, so every C++
  QSignalSpyCallbackSet behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSignalSpyCallbackSet yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSignalSpyCallbackSet::~QSignalSpyCallbackSet()': the destructor:
    Python removes its C++ QSignalSpyCallbackSet by it, and has no other use
    for it.
  - Qt's 'reads the data member BeginCallback
    QSignalSpyCallbackSet::signal_begin_callback': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member BeginCallback
    QSignalSpyCallbackSet::slot_begin_callback': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member EndCallback
    QSignalSpyCallbackSet::signal_end_callback': gives a type Python has no
    way to take yet.
  - Qt's 'reads the data member EndCallback
    QSignalSpyCallbackSet::slot_end_callback': gives a type Python has no way
    to take yet.

  What to expect
  --------------

  - The C++ QSignalSpyCallbackSet is created at the first use, not by
    'QSignalSpyCallbackSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSignalSpyCallbackSet back gives a copy the ritual
    made for Python, in a new cute QSignalSpyCallbackSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSignalSpyCallbackSet'

  #  Qt's '~QSignalSpyCallbackSet()'. Naming it makes this a value class:
  #  Python owns every C++ QSignalSpyCallbackSet behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSignalSpyCallbackSetD1Ev'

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

  def __copy__(self) -> QSignalSpyCallbackSet:
    """
    Gives a new QSignalSpyCallbackSet made by Qt's copy constructor: a C++
    QSignalSpyCallbackSet of its own, which Python owns, holding what this
    one holds.
    """
    return QSignalSpyCallbackSet(self)

  def __deepcopy__(self, memo: dict) -> QSignalSpyCallbackSet:
    """As '__copy__': C++ copies a QSignalSpyCallbackSet whole."""
    return QSignalSpyCallbackSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSignalSpyCallbackSet::QSignalSpyCallbackSet()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsignalspycallbackset.html#QSignalSpyCallbackSet
    """
    #  QSignalSpyCallbackSet::QSignalSpyCallbackSet()
    self._noteCreation(QSignalSpyCallbackSet, lambda: Rituals.call(
        'ritual_ZN21QSignalSpyCallbackSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSignalSpyCallbackSet) -> None:
    """
    Notes what was given, for Qt's
    'QSignalSpyCallbackSet::QSignalSpyCallbackSet(const QSignalSpyCallbackSet
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsignalspycallbackset.html#QSignalSpyCallbackSet

    Parameters
    ----------

    other : QSignalSpyCallbackSet
      Passed on as a value: Qt reads the C++ QSignalSpyCallbackSet, which
      stays Python's own.
    """
    #  QSignalSpyCallbackSet::QSignalSpyCallbackSet(const
    #      QSignalSpyCallbackSet &other)
    self._noteCreation(QSignalSpyCallbackSet, lambda: Rituals.call(
        'ritual_ZN21QSignalSpyCallbackSetC1ERKS_', self._valueOf(other),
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
