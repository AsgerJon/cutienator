"""
QProximityReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qproximitysensor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QProximityReadingPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QProximityReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProximityReadingPrivate: a plain Python object
  standing in front of one C++ QProximityReadingPrivate.

  C++ hands a QProximityReadingPrivate around as a copy, so every C++
  QProximityReadingPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QProximityReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QProximityReadingPrivate that Python can read are attributes, 1 in all:
  'close'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProximityReadingPrivate::~QProximityReadingPrivate()': the
    destructor: Python removes its C++ QProximityReadingPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QProximityReadingPrivate is created at the first use, not by
    'QProximityReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QProximityReadingPrivate back gives a copy the ritual
    made for Python, in a new cute QProximityReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProximityReadingPrivate'

  #  Qt's '~QProximityReadingPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QProximityReadingPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QProximityReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QProximityReadingPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  close = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @close.GET
  def _getClose(self) -> bool:
    """
    Reads Qt's data member 'bool QProximityReadingPrivate::close'.
    """
    #  reads the data member bool QProximityReadingPrivate::close
    return self.uglySide.call('ritual_get_24QProximityReadingPrivate5close')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @close.SET
  def _setClose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QProximityReadingPrivate::close'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('close', value, bool)
    #  writes the data member bool QProximityReadingPrivate::close
    self.uglySide.call('ritual_set_24QProximityReadingPrivate5close', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QProximityReadingPrivate:
    """
    Gives a new QProximityReadingPrivate made by Qt's copy constructor: a C++
    QProximityReadingPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QProximityReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QProximityReadingPrivate:
    """As '__copy__': C++ copies a QProximityReadingPrivate whole."""
    return QProximityReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QProximityReadingPrivate::QProximityReadingPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qproximityreadingprivate.html
    """
    #  QProximityReadingPrivate::QProximityReadingPrivate()
    self._noteCreation(QProximityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN24QProximityReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProximityReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QProximityReadingPrivate::QProximityReadingPrivate(const
    QProximityReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qproximityreadingprivate.html

    Parameters
    ----------

    other : QProximityReadingPrivate
      Passed on as a value: Qt reads the C++ QProximityReadingPrivate, which
      stays Python's own.
    """
    #  QProximityReadingPrivate::QProximityReadingPrivate(const
    #      QProximityReadingPrivate &other)
    self._noteCreation(QProximityReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN24QProximityReadingPrivateC1ERKS_',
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
