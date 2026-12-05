"""
QMutexPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmutex_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMutexPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']


class QMutexPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMutexPrivate: a plain Python object standing in
  front of one C++ QMutexPrivate.

  C++ hands a QMutexPrivate around as a copy, so every C++ QMutexPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMutexPrivate that has a ritual and that Python can
  call so far, 3 names in all: 'wait', 'wakeUp', 'ref'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QMutexPrivate
  that Python can read are attributes, 4 in all: 'refCount', 'id', 'waiters',
  'possiblyUnlocked'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMutexPrivate::~QMutexPrivate()': the destructor: Python removes
    its C++ QMutexPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 leans on 'QMutexPrivate.

  What to expect
  --------------

  - The C++ QMutexPrivate is created at the first use, not by
    'QMutexPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMutexPrivate back gives a copy the ritual made for
    Python, in a new cute QMutexPrivate.
  - Each name of Qt's QMutexPrivate that has no cute function yet,
    'allocate', 'deref', 'derefWaiters', 'release', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMutexPrivate'

  #  Qt's '~QMutexPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QMutexPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QMutexPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMutexPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  refCount = Field()
  id = Field()
  waiters = Field()
  possiblyUnlocked = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.GET
  def _getRefCount(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QMutexPrivate::refCount' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMutexPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QMutexPrivate::refCount
    address = self.uglySide.call('ritual_get_13QMutexPrivate8refCount')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QMutexPrivate::id'.
    """
    #  reads the data member int QMutexPrivate::id
    return self.uglySide.call('ritual_get_13QMutexPrivate2id')

  @waiters.GET
  def _getWaiters(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QMutexPrivate::waiters' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMutexPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QMutexPrivate::waiters
    address = self.uglySide.call('ritual_get_13QMutexPrivate7waiters')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @possiblyUnlocked.GET
  def _getPossiblyUnlocked(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QMutexPrivate::possiblyUnlocked' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMutexPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QAtomicInt QMutexPrivate::possiblyUnlocked
    address = self.uglySide.call(
        'ritual_get_13QMutexPrivate16possiblyUnlocked',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @refCount.SET
  def _setRefCount(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QMutexPrivate::refCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('refCount', value, QAtomicInt)
    #  writes the data member QAtomicInt QMutexPrivate::refCount
    self.uglySide.call(
        'ritual_set_13QMutexPrivate8refCount', self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMutexPrivate::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QMutexPrivate::id
    self.uglySide.call('ritual_set_13QMutexPrivate2id', value)

  @waiters.SET
  def _setWaiters(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QMutexPrivate::waiters'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('waiters', value, QAtomicInt)
    #  writes the data member QAtomicInt QMutexPrivate::waiters
    self.uglySide.call(
        'ritual_set_13QMutexPrivate7waiters', self._valueOf(value),
    )

  @possiblyUnlocked.SET
  def _setPossiblyUnlocked(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QMutexPrivate::possiblyUnlocked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('possiblyUnlocked', value, QAtomicInt)
    #  writes the data member QAtomicInt QMutexPrivate::possiblyUnlocked
    self.uglySide.call(
        'ritual_set_13QMutexPrivate16possiblyUnlocked', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMutexPrivate:
    """
    Gives a new QMutexPrivate made by Qt's copy constructor: a C++
    QMutexPrivate of its own, which Python owns, holding what this one holds.
    """
    return QMutexPrivate(self)

  def __deepcopy__(self, memo: dict) -> QMutexPrivate:
    """As '__copy__': C++ copies a QMutexPrivate whole."""
    return QMutexPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMutexPrivate::QMutexPrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmutexprivate.html#QMutexPrivate
    """
    #  QMutexPrivate::QMutexPrivate()
    self._noteCreation(QMutexPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMutexPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMutexPrivate) -> None:
    """
    Notes what was given, for Qt's 'QMutexPrivate::QMutexPrivate(const
    QMutexPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmutexprivate.html#QMutexPrivate

    Parameters
    ----------

    other : QMutexPrivate
      Passed on as a value: Qt reads the C++ QMutexPrivate, which stays
      Python's own.
    """
    #  QMutexPrivate::QMutexPrivate(const QMutexPrivate &other)
    self._noteCreation(QMutexPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMutexPrivateC1ERKS_', self._valueOf(other),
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

  @overload(QDeadlineTimer)
  def wait(self, timeout: QDeadlineTimer) -> bool:
    """
    Calls Qt's 'bool QMutexPrivate::wait(QDeadlineTimer timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qmutexprivate.html#wait

    Parameters
    ----------

    timeout : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.
    """
    #  bool QMutexPrivate::wait(QDeadlineTimer timeout)
    return self.uglySide.call(
        'ritual_ZN13QMutexPrivate4waitE14QDeadlineTimer',
        self._valueOf(timeout),
    )

  def wakeUp(self) -> None:
    """
    Calls Qt's 'void QMutexPrivate::wakeUp()'.

    Qt's own words: https://doc.qt.io/qt-6/qmutexprivate.html#wakeUp
    """
    #  void QMutexPrivate::wakeUp()
    self.uglySide.call('ritual_ZN13QMutexPrivate6wakeUpEv')

  def ref(self) -> bool:
    """
    Calls Qt's 'bool QMutexPrivate::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qmutexprivate.html#ref
    """
    #  bool QMutexPrivate::ref()
    return self.uglySide.call('ritual_ZN13QMutexPrivate3refEv')

  @staticmethod
  def allocate(*__, **_) -> Never:
    """
    Qt's 'QMutexPrivate *QMutexPrivate::allocate()': leans on
    'QMutexPrivate::allocate()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMutexPrivate.allocate' has no cute function yet. Qt's "
        "'QMutexPrivate *QMutexPrivate::allocate()': leans on "
        "'QMutexPrivate::allocate()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def deref(*__, **_) -> Never:
    """
    Qt's 'void QMutexPrivate::deref()': leans on 'QMutexPrivate::release()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMutexPrivate.deref' has no cute function yet. Qt's 'void "
        "QMutexPrivate::deref()': leans on 'QMutexPrivate::release()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def derefWaiters(*__, **_) -> Never:
    """
    Qt's 'void QMutexPrivate::derefWaiters(int value)': leans on
    'QMutexPrivate::derefWaiters(int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMutexPrivate.derefWaiters' has no cute function yet. Qt's 'void "
        "QMutexPrivate::derefWaiters(int value)': leans on "
        "'QMutexPrivate::derefWaiters(int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def release(*__, **_) -> Never:
    """
    Qt's 'void QMutexPrivate::release()': leans on
    'QMutexPrivate::release()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMutexPrivate.release' has no cute function yet. Qt's 'void "
        "QMutexPrivate::release()': leans on 'QMutexPrivate::release()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
