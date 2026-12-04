"""
QSocketNotifierSetUNIX binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSocketNotifierSetUNIX to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QHash


class QSocketNotifierSetUNIX(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSocketNotifierSetUNIX: a plain Python object
  standing in front of one C++ QSocketNotifierSetUNIX.

  C++ hands a QSocketNotifierSetUNIX around as a copy, so every C++
  QSocketNotifierSetUNIX behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSocketNotifierSetUNIX that has a ritual and that
  Python can call so far, 2 names in all: 'isEmpty', 'events'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSocketNotifierSetUNIX::~QSocketNotifierSetUNIX()': the destructor:
    Python removes its C++ QSocketNotifierSetUNIX by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSocketNotifierSetUNIX is created at the first use, not by
    'QSocketNotifierSetUNIX(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSocketNotifierSetUNIX back gives a copy the ritual
    made for Python, in a new cute QSocketNotifierSetUNIX.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSocketNotifierSetUNIX'

  #  Qt's '~QSocketNotifierSetUNIX()'. Naming it makes this a value class:
  #  Python owns every C++ QSocketNotifierSetUNIX behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSocketNotifierSetUNIXD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QSocketNotifierSetUNIX::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketnotifiersetunix.html#isEmpty
    """
    #  bool QSocketNotifierSetUNIX::isEmpty() const
    return self.uglySide.call('ritual_ZNK22QSocketNotifierSetUNIX7isEmptyEv')

  def events(self) -> int:
    """
    Calls Qt's 'short QSocketNotifierSetUNIX::events() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketnotifiersetunix.html#events
    """
    #  short QSocketNotifierSetUNIX::events() const
    return self.uglySide.call('ritual_ZNK22QSocketNotifierSetUNIX6eventsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSocketNotifierSetUNIX:
    """
    Gives a new QSocketNotifierSetUNIX made by Qt's copy constructor: a C++
    QSocketNotifierSetUNIX of its own, which Python owns, holding what this
    one holds.
    """
    return QSocketNotifierSetUNIX(self)

  def __deepcopy__(self, memo: dict) -> QSocketNotifierSetUNIX:
    """As '__copy__': C++ copies a QSocketNotifierSetUNIX whole."""
    return QSocketNotifierSetUNIX(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSocketNotifierSetUNIX::QSocketNotifierSetUNIX()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketnotifiersetunix.html#QSocketNotifierSetUNIX
    """
    #  QSocketNotifierSetUNIX::QSocketNotifierSetUNIX()
    self._noteCreation(QSocketNotifierSetUNIX, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QSocketNotifierSetUNIXC1Ev'))

  @overload(THIS)
  def __init__(self, other: QSocketNotifierSetUNIX) -> None:
    """
    Notes what was given, for Qt's
    'QSocketNotifierSetUNIX::QSocketNotifierSetUNIX(const
    QSocketNotifierSetUNIX &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketnotifiersetunix.html#QSocketNotifierSetUNIX

    Parameters
    ----------

    other : QSocketNotifierSetUNIX
      Passed on as a value: Qt reads the C++ QSocketNotifierSetUNIX, which
      stays Python's own.
    """
    #  QSocketNotifierSetUNIX::QSocketNotifierSetUNIX(const
    #      QSocketNotifierSetUNIX &other)
    self._noteCreation(QSocketNotifierSetUNIX, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QSocketNotifierSetUNIXC1ERKS_',
        self._valueOf(other)))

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


#  Qt's 'QHash<int, QSocketNotifierSetUNIX>': the QHash from a number to
#  QSocketNotifierSetUNIX, which 'QHash[int, QSocketNotifierSetUNIX]' gives.
#  It is completed here, in the file of the class of its values.
QHash.createKind(
    int, QSocketNotifierSetUNIX, 'value',
    make='ritual_map_make_QHash_int_QSocketNotifierSetUNIX',
    put='ritual_map_put_QHash_int_QSocketNotifierSetUNIX',
    size='ritual_map_size_QHash_int_QSocketNotifierSetUNIX',
    key='ritual_map_key_QHash_int_QSocketNotifierSetUNIX',
    value='ritual_map_value_QHash_int_QSocketNotifierSetUNIX',
    has='ritual_map_has_QHash_int_QSocketNotifierSetUNIX',
    get='ritual_map_get_QHash_int_QSocketNotifierSetUNIX',
    drop='ritual_map_drop_QHash_int_QSocketNotifierSetUNIX',
)
