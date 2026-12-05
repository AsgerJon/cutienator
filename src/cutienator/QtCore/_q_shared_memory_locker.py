"""
QSharedMemoryLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsharedmemory_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSharedMemoryLocker to be private: it declares the class in a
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

  from . import QSharedMemory
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSharedMemory = WAIT['QSharedMemory']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSharedMemoryLocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSharedMemoryLocker: a plain Python object standing
  in front of one C++ QSharedMemoryLocker.

  What exists
  -----------

  Every function of Qt's QSharedMemoryLocker that has a ritual and that
  Python can call so far, 2 names in all: 'swap', 'lock'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSharedMemoryLocker that Python can read are attributes, 1 in all: 'q_sm';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSharedMemoryLocker::QSharedMemoryLocker(QSharedMemoryLocker
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QSharedMemoryLocker
    &QSharedMemoryLocker::operator=(QSharedMemoryLocker &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QSharedMemoryLocker::~QSharedMemoryLocker()': the destructor:
    Python never removes a C++ QSharedMemoryLocker.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSharedMemoryLocker is created at the first use, not by
    'QSharedMemoryLocker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSharedMemoryLocker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSharedMemoryLocker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSharedMemoryLocker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_sm = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_sm.GET
  def _getQ_sm(self) -> Optional[QSharedMemory]:
    """
    Reads Qt's data member 'QSharedMemory * QSharedMemoryLocker::q_sm'.
    """
    #  reads the data member QSharedMemory * QSharedMemoryLocker::q_sm
    address = self.uglySide.call('ritual_get_19QSharedMemoryLocker4q_sm')
    from . import QSharedMemory
    return QSharedMemory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_sm.SET
  def _setQ_sm(self, value: QSharedMemory) -> None:
    """
    Writes Qt's data member 'QSharedMemory * QSharedMemoryLocker::q_sm'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSharedMemory
    if not isinstance(value, (QSharedMemory, NoneType)):
      raise TypeException('q_sm', value, QSharedMemory, NoneType)
    #  writes the data member QSharedMemory * QSharedMemoryLocker::q_sm
    self.uglySide.call(
        'ritual_set_19QSharedMemoryLocker4q_sm', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSharedMemory)
  @overload(NoneType)
  def __init__(self, sharedMemory: Optional[QSharedMemory]) -> None:
    """
    Notes what was given, for Qt's
    'QSharedMemoryLocker::QSharedMemoryLocker(QSharedMemory *sharedMemory)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsharedmemorylocker.html#QSharedMemoryLocker

    Parameters
    ----------

    sharedMemory : Optional[QSharedMemory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSharedMemoryLocker::QSharedMemoryLocker(QSharedMemory *sharedMemory)
    self._noteCreation(QSharedMemoryLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QSharedMemoryLockerC1EP13QSharedMemory',
        self._addressOf(sharedMemory),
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
  def swap(self, other: QSharedMemoryLocker) -> None:
    """
    Calls Qt's 'void QSharedMemoryLocker::swap(QSharedMemoryLocker &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedmemorylocker.html#swap

    Parameters
    ----------

    other : QSharedMemoryLocker
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSharedMemoryLocker::swap(QSharedMemoryLocker &other)
    self.uglySide.call(
        'ritual_ZN19QSharedMemoryLocker4swapERS_', self._addressOf(other),
    )

  def lock(self) -> bool:
    """
    Calls Qt's 'bool QSharedMemoryLocker::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qsharedmemorylocker.html#lock
    """
    #  bool QSharedMemoryLocker::lock()
    return self.uglySide.call('ritual_ZN19QSharedMemoryLocker4lockEv')
