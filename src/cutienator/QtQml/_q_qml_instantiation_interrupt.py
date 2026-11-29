"""
QQmlInstantiationInterrupt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvme_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlInstantiationInterrupt to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QQmlInstantiationInterrupt(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlInstantiationInterrupt: a plain Python object
  standing in front of one C++ QQmlInstantiationInterrupt.

  C++ hands a QQmlInstantiationInterrupt around as a copy, so every C++
  QQmlInstantiationInterrupt behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlInstantiationInterrupt that has a ritual and
  that Python can call so far, 1 name in all: 'shouldInterrupt'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQmlInstantiationInterrupt that Python can read are attributes, 1 in all:
  'deadline'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(std::atomic<bool>
    *runWhile, QDeadlineTimer deadline)': names 'std::atomic<bool>', which
    has no cute class yet.
  - Qt's 'QQmlInstantiationInterrupt::~QQmlInstantiationInterrupt()': the
    destructor: Python removes its C++ QQmlInstantiationInterrupt by it, and
    has no other use for it.
  - Qt's 'reads the data member Mode QQmlInstantiationInterrupt::mode': gives
    the enum 'QQmlInstantiationInterrupt::Mode', whose class cannot be named
    here.
  - Qt's 'reads the data member std::atomic<bool> *
    QQmlInstantiationInterrupt::runWhile': gives 'std::atomic<bool>', which
    has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlInstantiationInterrupt is created at the first use, not by
    'QQmlInstantiationInterrupt(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlInstantiationInterrupt back gives a copy the
    ritual made for Python, in a new cute QQmlInstantiationInterrupt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlInstantiationInterrupt'

  #  What C++ makes a QQmlInstantiationInterrupt of, unasked, where a
  #  QQmlInstantiationInterrupt is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlInstantiationInterrupt is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QDeadlineTimer',)

  #  Qt's '~QQmlInstantiationInterrupt()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlInstantiationInterrupt behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQmlInstantiationInterruptD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlInstantiationInterrupt, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  deadline = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deadline.GET
  def _getDeadline(self) -> QDeadlineTimer:
    """
    Reads Qt's data member 'QDeadlineTimer
    QQmlInstantiationInterrupt::deadline' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlInstantiationInterrupt. It keeps this object alive while it is held.
    """
    #  reads the data member QDeadlineTimer
    #      QQmlInstantiationInterrupt::deadline
    address = self.uglySide.call(
        'ritual_get_26QQmlInstantiationInterrupt8deadline',
    )
    from ..QtCore import QDeadlineTimer
    return QDeadlineTimer._cuteInside(address, self)

  def shouldInterrupt(self) -> bool:
    """
    Calls Qt's 'bool QQmlInstantiationInterrupt::shouldInterrupt() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiationinterrupt.html#shouldInterrupt
    """
    #  bool QQmlInstantiationInterrupt::shouldInterrupt() const
    return self.uglySide.call(
        'ritual_ZNK26QQmlInstantiationInterrupt15shouldInterruptEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deadline.SET
  def _setDeadline(self, value: QDeadlineTimer) -> None:
    """
    Writes Qt's data member 'QDeadlineTimer
    QQmlInstantiationInterrupt::deadline'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QDeadlineTimer
    if not isinstance(value, QDeadlineTimer):
      raise TypeException('deadline', value, QDeadlineTimer)
    #  writes the data member QDeadlineTimer
    #      QQmlInstantiationInterrupt::deadline
    self.uglySide.call(
        'ritual_set_26QQmlInstantiationInterrupt8deadline',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlInstantiationInterrupt:
    """
    Gives a new QQmlInstantiationInterrupt made by Qt's copy constructor: a
    C++ QQmlInstantiationInterrupt of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlInstantiationInterrupt(self)

  def __deepcopy__(self, memo: dict) -> QQmlInstantiationInterrupt:
    """As '__copy__': C++ copies a QQmlInstantiationInterrupt whole."""
    return QQmlInstantiationInterrupt(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInstantiationInterrupt::QQmlInstantiationInterrupt()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiationinterrupt.html
    """
    #  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt()
    self._noteCreation(QQmlInstantiationInterrupt, lambda: Rituals.call(
        'ritual_ZN26QQmlInstantiationInterruptC1Ev',
    ))

  @overload(QDeadlineTimer)
  def __init__(self, deadline: QDeadlineTimer) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(QDeadlineTimer
    deadline)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiationinterrupt.html

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(QDeadlineTimer
    #      deadline)
    self._noteCreation(QQmlInstantiationInterrupt, lambda: Rituals.call(
        'ritual_ZN26QQmlInstantiationInterruptC1E14QDeadlineTimer',
        self._valueOf(deadline),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlInstantiationInterrupt) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(const
    QQmlInstantiationInterrupt &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinstantiationinterrupt.html

    Parameters
    ----------

    other : QQmlInstantiationInterrupt
      Passed on as a value: Qt reads the C++ QQmlInstantiationInterrupt,
      which stays Python's own.
    """
    #  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(const
    #      QQmlInstantiationInterrupt &other)
    self._noteCreation(QQmlInstantiationInterrupt, lambda: Rituals.call(
        'ritual_ZN26QQmlInstantiationInterruptC1ERKS_', self._valueOf(other),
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
