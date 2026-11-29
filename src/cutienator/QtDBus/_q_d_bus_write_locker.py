"""
QDBusWriteLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusthreaddebug_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusWriteLocker to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDBusLockerBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusWriteLocker(QDBusLockerBase):
  """
  The cute side of Qt's QDBusWriteLocker: a plain Python object standing in
  front of one C++ QDBusWriteLocker.

  It is built on the cute 'QDBusLockerBase', as Qt's QDBusWriteLocker is
  built on Qt's QDBusLockerBase, and has everything that class has.

  C++ hands a QDBusWriteLocker around as a copy, so every C++
  QDBusWriteLocker behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDBusWriteLocker yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QDBusWriteLocker that Python
  can read are attributes, 1 in all: 'self'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusWriteLocker::QDBusWriteLocker(ThreadAction a,
    QDBusConnectionPrivate *s)': names the enum 'ThreadAction', whose class
    cannot be named here.
  - Qt's 'QDBusWriteLocker::~QDBusWriteLocker()': the destructor: Python
    removes its C++ QDBusWriteLocker by it, and has no other use for it.
  - Qt's 'reads the data member ThreadAction QDBusWriteLocker::action': gives
    the enum 'ThreadAction', whose class cannot be named here.

  What to expect
  --------------

  - The C++ QDBusWriteLocker is created at the first use, not by
    'QDBusWriteLocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusWriteLocker back gives a copy the ritual made
    for Python, in a new cute QDBusWriteLocker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusWriteLocker'

  #  Qt's '~QDBusWriteLocker()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusWriteLocker behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QDBusWriteLockerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusWriteLocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  self = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.GET
  def _getSelf(self) -> Optional[QDBusConnectionPrivate]:
    """
    Reads Qt's data member 'QDBusConnectionPrivate * QDBusWriteLocker::self'.
    """
    #  reads the data member QDBusConnectionPrivate * QDBusWriteLocker::self
    address = self.uglySide.call('ritual_get_16QDBusWriteLocker4self')
    from . import QDBusConnectionPrivate
    return QDBusConnectionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.SET
  def _setSelf(self, value: QDBusConnectionPrivate) -> None:
    """
    Writes Qt's data member 'QDBusConnectionPrivate *
    QDBusWriteLocker::self'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QDBusConnectionPrivate
    if not isinstance(value, (QDBusConnectionPrivate, NoneType)):
      raise TypeException('self', value, QDBusConnectionPrivate, NoneType)
    #  writes the data member QDBusConnectionPrivate * QDBusWriteLocker::self
    self.uglySide.call(
        'ritual_set_16QDBusWriteLocker4self', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusWriteLocker:
    """
    Gives a new QDBusWriteLocker made by Qt's copy constructor: a C++
    QDBusWriteLocker of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusWriteLocker(self)

  def __deepcopy__(self, memo: dict) -> QDBusWriteLocker:
    """As '__copy__': C++ copies a QDBusWriteLocker whole."""
    return QDBusWriteLocker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QDBusWriteLocker) -> None:
    """
    Notes what was given, for Qt's 'QDBusWriteLocker::QDBusWriteLocker(const
    QDBusWriteLocker &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuswritelocker.html#QDBusWriteLocker

    Parameters
    ----------

    other : QDBusWriteLocker
      Passed on as a value: Qt reads the C++ QDBusWriteLocker, which stays
      Python's own.
    """
    #  QDBusWriteLocker::QDBusWriteLocker(const QDBusWriteLocker &other)
    self._noteCreation(QDBusWriteLocker, lambda: Rituals.call(
        'ritual_ZN16QDBusWriteLockerC1ERKS_', self._valueOf(other),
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
