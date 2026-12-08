"""
QSystemSemaphorePosix binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsystemsemaphore_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSystemSemaphorePosix to be private: it declares the class in a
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
from . import QNativeIpcKey, QSystemSemaphore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSystemSemaphorePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSystemSemaphorePrivate = WAIT['QSystemSemaphorePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSystemSemaphorePosix(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSystemSemaphorePosix: a plain Python object standing
  in front of one C++ QSystemSemaphorePosix.

  C++ hands a QSystemSemaphorePosix around as a copy, so every C++
  QSystemSemaphorePosix behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSystemSemaphorePosix that has a ritual and that
  Python can call so far, 5 names in all: 'supports', 'runtimeSupportCheck',
  'handle', 'cleanHandle', 'modifySemaphore'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSystemSemaphorePosix that
  Python can read are attributes, 2 in all: 'semaphore', 'createdSemaphore';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSystemSemaphorePosix::~QSystemSemaphorePosix()': the destructor:
    Python removes its C++ QSystemSemaphorePosix by it, and has no other use
    for it.
  - Qt's 'writes the data member sem_t * QSystemSemaphorePosix::semaphore': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSystemSemaphorePosix is created at the first use, not by
    'QSystemSemaphorePosix(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSystemSemaphorePosix back gives a copy the ritual
    made for Python, in a new cute QSystemSemaphorePosix.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QNativeIpcKey.Type)
  def supports(type: QNativeIpcKey.Type) -> bool:
    """
    Calls Qt's 'bool QSystemSemaphorePosix::supports(QNativeIpcKey::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#supports

    Parameters
    ----------

    type : QNativeIpcKey.Type
      Passed on as its number.
    """
    #  bool QSystemSemaphorePosix::supports(QNativeIpcKey::Type type)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN21QSystemSemaphorePosix8supportsEN13QNativeIpcKey4TypeE',
        type.value,
    )

  @staticmethod
  def runtimeSupportCheck() -> bool:
    """
    Calls Qt's 'bool QSystemSemaphorePosix::runtimeSupportCheck()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#runtimeSupportCheck
    """
    #  bool QSystemSemaphorePosix::runtimeSupportCheck()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN21QSystemSemaphorePosix19runtimeSupportCheckEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSystemSemaphorePosix'

  #  Qt's '~QSystemSemaphorePosix()'. Naming it makes this a value class:
  #  Python owns every C++ QSystemSemaphorePosix behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSystemSemaphorePosixD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSystemSemaphorePosix, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  semaphore = Field()
  createdSemaphore = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @semaphore.GET
  def _getSemaphore(self) -> Optional[int]:
    """
    Reads Qt's data member 'sem_t * QSystemSemaphorePosix::semaphore'.
    """
    #  reads the data member sem_t * QSystemSemaphorePosix::semaphore
    return self.uglySide.call('ritual_get_21QSystemSemaphorePosix9semaphore')

  @createdSemaphore.GET
  def _getCreatedSemaphore(self) -> bool:
    """
    Reads Qt's data member 'bool QSystemSemaphorePosix::createdSemaphore'.
    """
    #  reads the data member bool QSystemSemaphorePosix::createdSemaphore
    return self.uglySide.call(
        'ritual_get_21QSystemSemaphorePosix16createdSemaphore',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @createdSemaphore.SET
  def _setCreatedSemaphore(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSystemSemaphorePosix::createdSemaphore'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('createdSemaphore', value, bool)
    #  writes the data member bool QSystemSemaphorePosix::createdSemaphore
    self.uglySide.call(
        'ritual_set_21QSystemSemaphorePosix16createdSemaphore', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSystemSemaphorePosix:
    """
    Gives a new QSystemSemaphorePosix made by Qt's copy constructor: a C++
    QSystemSemaphorePosix of its own, which Python owns, holding what this
    one holds.
    """
    return QSystemSemaphorePosix(self)

  def __deepcopy__(self, memo: dict) -> QSystemSemaphorePosix:
    """As '__copy__': C++ copies a QSystemSemaphorePosix whole."""
    return QSystemSemaphorePosix(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSystemSemaphorePosix::QSystemSemaphorePosix()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#QSystemSemaphorePosix
    """
    #  QSystemSemaphorePosix::QSystemSemaphorePosix()
    self._noteCreation(QSystemSemaphorePosix, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QSystemSemaphorePosixC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSystemSemaphorePosix) -> None:
    """
    Notes what was given, for Qt's
    'QSystemSemaphorePosix::QSystemSemaphorePosix(const QSystemSemaphorePosix
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#QSystemSemaphorePosix

    Parameters
    ----------

    other : QSystemSemaphorePosix
      Passed on as a value: Qt reads the C++ QSystemSemaphorePosix, which
      stays Python's own.
    """
    #  QSystemSemaphorePosix::QSystemSemaphorePosix(const
    #      QSystemSemaphorePosix &other)
    self._noteCreation(QSystemSemaphorePosix, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QSystemSemaphorePosixC1ERKS_',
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

  @overload(QSystemSemaphorePrivate, QSystemSemaphore.AccessMode)
  @overload(NoneType, QSystemSemaphore.AccessMode)
  def handle(
      self,
      self_: Optional[QSystemSemaphorePrivate],
      mode: QSystemSemaphore.AccessMode,
  ) -> bool:
    """
    Calls Qt's 'bool QSystemSemaphorePosix::handle(QSystemSemaphorePrivate
    *self_, QSystemSemaphore::AccessMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#handle

    Parameters
    ----------

    self_ : Optional[QSystemSemaphorePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : QSystemSemaphore.AccessMode
      Passed on as its number.
    """
    #  bool QSystemSemaphorePosix::handle(QSystemSemaphorePrivate *self_,
    #      QSystemSemaphore::AccessMode mode)
    return self.uglySide.call(
        'ritual_ZN21QSystemSemaphorePosix6handleEP23QSystemSemaphorePrivate'
        'N16QSystemSemaphore10AccessModeE',
        self._addressOf(self_), mode.value,
    )

  @overload(QSystemSemaphorePrivate)
  @overload(NoneType)
  def cleanHandle(self, self_: Optional[QSystemSemaphorePrivate]) -> None:
    """
    Calls Qt's 'void
    QSystemSemaphorePosix::cleanHandle(QSystemSemaphorePrivate *self_)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#cleanHandle

    Parameters
    ----------

    self_ : Optional[QSystemSemaphorePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSystemSemaphorePosix::cleanHandle(QSystemSemaphorePrivate
    #      *self_)
    self.uglySide.call(
        'ritual_ZN21QSystemSemaphorePosix11cleanHandleEP23QSystemSemaphoreP'
        'rivate',
        self._addressOf(self_),
    )

  @overload(QSystemSemaphorePrivate, int)
  @overload(NoneType, int)
  def modifySemaphore(
      self,
      self_: Optional[QSystemSemaphorePrivate],
      count: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSystemSemaphorePosix::modifySemaphore(QSystemSemaphorePrivate *self_,
    int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreposix.html#modifySemaphore

    Parameters
    ----------

    self_ : Optional[QSystemSemaphorePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    count : int
      Passed on as it is.
    """
    #  bool QSystemSemaphorePosix::modifySemaphore(QSystemSemaphorePrivate
    #      *self_, int count)
    return self.uglySide.call(
        'ritual_ZN21QSystemSemaphorePosix15modifySemaphoreEP23QSystemSemaph'
        'orePrivatei',
        self._addressOf(self_), count,
    )
