"""
QDBusReadLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusthreaddebug_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusReadLocker to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import ThreadAction, QDBusLockerBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDBusConnectionPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusConnectionPrivate = WAIT['QDBusConnectionPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusReadLocker(QDBusLockerBase):
  """
  The cute side of Qt's QDBusReadLocker: a plain Python object standing in
  front of one C++ QDBusReadLocker.

  It is built on the cute 'QDBusLockerBase', as Qt's QDBusReadLocker is built
  on Qt's QDBusLockerBase, and has everything that class has.

  C++ hands a QDBusReadLocker around as a copy, so every C++ QDBusReadLocker
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDBusReadLocker yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDBusReadLocker that Python
  can read are attributes, 2 in all: 'self', 'action'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusReadLocker::~QDBusReadLocker()': the destructor: Python
    removes its C++ QDBusReadLocker by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusReadLocker is created at the first use, not by
    'QDBusReadLocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusReadLocker back gives a copy the ritual made for
    Python, in a new cute QDBusReadLocker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusReadLocker'

  #  Qt's '~QDBusReadLocker()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusReadLocker behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDBusReadLockerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusReadLocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  self = Field()
  action = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.GET
  def _getSelf(self) -> Optional[QDBusConnectionPrivate]:
    """
    Reads Qt's data member 'QDBusConnectionPrivate * QDBusReadLocker::self'.
    """
    #  reads the data member QDBusConnectionPrivate * QDBusReadLocker::self
    address = self.uglySide.call('ritual_get_15QDBusReadLocker4self')
    from . import QDBusConnectionPrivate
    return QDBusConnectionPrivate._cuteAt(address)

  @action.GET
  def _getAction(self) -> ThreadAction:
    """
    Reads Qt's data member 'ThreadAction QDBusReadLocker::action'.
    """
    #  reads the data member ThreadAction QDBusReadLocker::action
    return ThreadAction(self.uglySide.call(
        'ritual_get_15QDBusReadLocker6action',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.SET
  def _setSelf(self, value: QDBusConnectionPrivate) -> None:
    """
    Writes Qt's data member 'QDBusConnectionPrivate * QDBusReadLocker::self'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDBusConnectionPrivate
    if not isinstance(value, (QDBusConnectionPrivate, NoneType)):
      raise TypeException('self', value, QDBusConnectionPrivate, NoneType)
    #  writes the data member QDBusConnectionPrivate * QDBusReadLocker::self
    self.uglySide.call(
        'ritual_set_15QDBusReadLocker4self', self._addressOf(value),
    )

  @action.SET
  def _setAction(self, value: ThreadAction) -> None:
    """
    Writes Qt's data member 'ThreadAction QDBusReadLocker::action'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ThreadAction):
      raise TypeException('action', value, ThreadAction)
    #  writes the data member ThreadAction QDBusReadLocker::action
    self.uglySide.call('ritual_set_15QDBusReadLocker6action', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusReadLocker:
    """
    Gives a new QDBusReadLocker made by Qt's copy constructor: a C++
    QDBusReadLocker of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusReadLocker(self)

  def __deepcopy__(self, memo: dict) -> QDBusReadLocker:
    """As '__copy__': C++ copies a QDBusReadLocker whole."""
    return QDBusReadLocker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(ThreadAction, QDBusConnectionPrivate)
  @overload(ThreadAction, NoneType)
  def __init__(
      self,
      a: ThreadAction,
      s: Optional[QDBusConnectionPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDBusReadLocker::QDBusReadLocker(ThreadAction a, QDBusConnectionPrivate
    *s)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusreadlocker.html#QDBusReadLocker

    Parameters
    ----------

    a : ThreadAction
      Passed on as its number.

    s : Optional[QDBusConnectionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDBusReadLocker::QDBusReadLocker(ThreadAction a,
    #      QDBusConnectionPrivate *s)
    self._noteCreation(QDBusReadLocker, lambda: Rituals.callFrom(
        'QtDBus',
        'ritual_ZN15QDBusReadLockerC1E12ThreadActionP22QDBusConnectionPriva'
        'te',
        a.value, self._addressOf(s),
    ))

  @overload(THIS)
  def __init__(self, other: QDBusReadLocker) -> None:
    """
    Notes what was given, for Qt's 'QDBusReadLocker::QDBusReadLocker(const
    QDBusReadLocker &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusreadlocker.html#QDBusReadLocker

    Parameters
    ----------

    other : QDBusReadLocker
      Passed on as a value: Qt reads the C++ QDBusReadLocker, which stays
      Python's own.
    """
    #  QDBusReadLocker::QDBusReadLocker(const QDBusReadLocker &other)
    self._noteCreation(QDBusReadLocker, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN15QDBusReadLockerC1ERKS_', self._valueOf(other),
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
