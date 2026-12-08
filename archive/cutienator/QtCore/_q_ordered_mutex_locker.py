"""
QOrderedMutexLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qorderedmutexlocker_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QOrderedMutexLocker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QBasicMutex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBasicMutex = WAIT['QBasicMutex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOrderedMutexLocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOrderedMutexLocker: a plain Python object standing
  in front of one C++ QOrderedMutexLocker.

  What exists
  -----------

  Every function of Qt's QOrderedMutexLocker that has a ritual and that
  Python can call so far, 4 names in all: 'swap', 'relock', 'dismiss',
  'unlock'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QOrderedMutexLocker that Python can read are attributes, 3
  in all: 'mtx1', 'mtx2', 'locked'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOrderedMutexLocker
    &QOrderedMutexLocker::operator=(QOrderedMutexLocker &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QOrderedMutexLocker::QOrderedMutexLocker(QOrderedMutexLocker
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QOrderedMutexLocker::~QOrderedMutexLocker()': the destructor:
    Python never removes a C++ QOrderedMutexLocker.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QOrderedMutexLocker is created at the first use, not by
    'QOrderedMutexLocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOrderedMutexLocker.
  - Qt's QOrderedMutexLocker has static functions beside functions of the
    object at 'relock'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOrderedMutexLocker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOrderedMutexLocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mtx1 = Field()
  mtx2 = Field()
  locked = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mtx1.GET
  def _getMtx1(self) -> Optional[QBasicMutex]:
    """
    Reads Qt's data member 'QBasicMutex * QOrderedMutexLocker::mtx1'.
    """
    #  reads the data member QBasicMutex * QOrderedMutexLocker::mtx1
    address = self.uglySide.call('ritual_get_19QOrderedMutexLocker4mtx1')
    from . import QBasicMutex
    return QBasicMutex._cuteAt(address)

  @mtx2.GET
  def _getMtx2(self) -> Optional[QBasicMutex]:
    """
    Reads Qt's data member 'QBasicMutex * QOrderedMutexLocker::mtx2'.
    """
    #  reads the data member QBasicMutex * QOrderedMutexLocker::mtx2
    address = self.uglySide.call('ritual_get_19QOrderedMutexLocker4mtx2')
    from . import QBasicMutex
    return QBasicMutex._cuteAt(address)

  @locked.GET
  def _getLocked(self) -> bool:
    """
    Reads Qt's data member 'bool QOrderedMutexLocker::locked'.
    """
    #  reads the data member bool QOrderedMutexLocker::locked
    return self.uglySide.call('ritual_get_19QOrderedMutexLocker6locked')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mtx1.SET
  def _setMtx1(self, value: QBasicMutex) -> None:
    """
    Writes Qt's data member 'QBasicMutex * QOrderedMutexLocker::mtx1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBasicMutex
    if not isinstance(value, (QBasicMutex, NoneType)):
      raise TypeException('mtx1', value, QBasicMutex, NoneType)
    #  writes the data member QBasicMutex * QOrderedMutexLocker::mtx1
    self.uglySide.call(
        'ritual_set_19QOrderedMutexLocker4mtx1', self._addressOf(value),
    )

  @mtx2.SET
  def _setMtx2(self, value: QBasicMutex) -> None:
    """
    Writes Qt's data member 'QBasicMutex * QOrderedMutexLocker::mtx2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBasicMutex
    if not isinstance(value, (QBasicMutex, NoneType)):
      raise TypeException('mtx2', value, QBasicMutex, NoneType)
    #  writes the data member QBasicMutex * QOrderedMutexLocker::mtx2
    self.uglySide.call(
        'ritual_set_19QOrderedMutexLocker4mtx2', self._addressOf(value),
    )

  @locked.SET
  def _setLocked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOrderedMutexLocker::locked'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('locked', value, bool)
    #  writes the data member bool QOrderedMutexLocker::locked
    self.uglySide.call('ritual_set_19QOrderedMutexLocker6locked', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBasicMutex, QBasicMutex)
  @overload(QBasicMutex, NoneType)
  @overload(NoneType, QBasicMutex)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      m1: Optional[QBasicMutex],
      m2: Optional[QBasicMutex],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOrderedMutexLocker::QOrderedMutexLocker(QBasicMutex *m1, QBasicMutex
    *m2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qorderedmutexlocker.html#QOrderedMutexLocker

    Parameters
    ----------

    m1 : Optional[QBasicMutex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    m2 : Optional[QBasicMutex]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOrderedMutexLocker::QOrderedMutexLocker(QBasicMutex *m1, QBasicMutex
    #      *m2)
    self._noteCreation(QOrderedMutexLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QOrderedMutexLockerC1EP11QBasicMutexS1_',
        self._addressOf(m1), self._addressOf(m2),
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

  @overload(THIS)
  def swap(self, other: QOrderedMutexLocker) -> None:
    """
    Calls Qt's 'void QOrderedMutexLocker::swap(QOrderedMutexLocker &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qorderedmutexlocker.html#swap

    Parameters
    ----------

    other : QOrderedMutexLocker
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QOrderedMutexLocker::swap(QOrderedMutexLocker &other)
    self.uglySide.call(
        'ritual_ZN19QOrderedMutexLocker4swapERS_', self._addressOf(other),
    )

  @overload()
  def relock(self) -> None:
    """
    Calls Qt's 'void QOrderedMutexLocker::relock()'.

    Qt's own words: https://doc.qt.io/qt-6/qorderedmutexlocker.html#relock
    """
    #  void QOrderedMutexLocker::relock()
    self.uglySide.call('ritual_ZN19QOrderedMutexLocker6relockEv')

  @staticmethod
  @overload(QBasicMutex, QBasicMutex)
  @overload(QBasicMutex, NoneType)
  @overload(NoneType, QBasicMutex)
  @overload(NoneType, NoneType)
  def relock(
      mtx1: Optional[QBasicMutex],
      mtx2: Optional[QBasicMutex],
  ) -> bool:
    """
    Calls Qt's 'bool QOrderedMutexLocker::relock(QBasicMutex *mtx1,
    QBasicMutex *mtx2)'.

    Qt's own words: https://doc.qt.io/qt-6/qorderedmutexlocker.html#relock

    Parameters
    ----------

    mtx1 : Optional[QBasicMutex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mtx2 : Optional[QBasicMutex]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOrderedMutexLocker::relock(QBasicMutex *mtx1, QBasicMutex *mtx2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN19QOrderedMutexLocker6relockEP11QBasicMutexS1_',
        CuteMixin._addressOf(mtx1), CuteMixin._addressOf(mtx2),
    )

  @overload(QBasicMutex, QBasicMutex)
  @overload(QBasicMutex, NoneType)
  @overload(NoneType, QBasicMutex)
  @overload(NoneType, NoneType)
  def relock(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QOrderedMutexLocker.relock(...)',
    which calls Qt's 'static bool QOrderedMutexLocker::relock(QBasicMutex
    *mtx1, QBasicMutex *mtx2)'.
    """
    return QOrderedMutexLocker.relock(*args, **kwargs)

  def dismiss(self) -> None:
    """
    Calls Qt's 'void QOrderedMutexLocker::dismiss()'.

    Qt's own words: https://doc.qt.io/qt-6/qorderedmutexlocker.html#dismiss
    """
    #  void QOrderedMutexLocker::dismiss()
    self.uglySide.call('ritual_ZN19QOrderedMutexLocker7dismissEv')

  def unlock(self) -> None:
    """
    Calls Qt's 'void QOrderedMutexLocker::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qorderedmutexlocker.html#unlock
    """
    #  void QOrderedMutexLocker::unlock()
    self.uglySide.call('ritual_ZN19QOrderedMutexLocker6unlockEv')
