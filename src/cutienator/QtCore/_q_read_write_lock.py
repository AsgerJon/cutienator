"""
QReadWriteLock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qreadwritelock.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QBasicReadWriteLock

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QReadWriteLockPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QReadWriteLockPrivate = WAIT['QReadWriteLockPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QReadWriteLock(QBasicReadWriteLock):
  """
  The cute side of Qt's QReadWriteLock: a plain Python object standing in
  front of one C++ QReadWriteLock.

  It is built on the cute 'QBasicReadWriteLock', as Qt's QReadWriteLock is
  built on Qt's QBasicReadWriteLock, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QReadWriteLock that has a ritual and that Python can
  call so far, 6 names in all: 'tryLockForRead', 'tryLockForWrite',
  'initRecursiveHelper', 'destroyRecursiveHelper', 'initRecursiveInline',
  'destroyRecursiveInline'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QReadWriteLock::~QReadWriteLock()': the destructor: Python never
    removes a C++ QReadWriteLock.

  What to expect
  --------------

  - The C++ QReadWriteLock is created at the first use, not by
    'QReadWriteLock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QReadWriteLock.
  """

  #  The enums Qt writes inside QReadWriteLock, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RecursionMode(CuteNum):
    """
    The enum 'QReadWriteLock::RecursionMode' of Qt, with the 2 names Qt gives
    in it.
    """

    NonRecursive = Kee[int](0)
    Recursive = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def initRecursiveHelper() -> Optional[int]:
    """
    Calls Qt's 'void *QReadWriteLock::initRecursiveHelper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#initRecursiveHelper

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QReadWriteLock::initRecursiveHelper()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QReadWriteLock19initRecursiveHelperEv',
    )

  @staticmethod
  @overload(object)
  def destroyRecursiveHelper(dd: object) -> None:
    """
    Calls Qt's 'void QReadWriteLock::destroyRecursiveHelper(void *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#destroyRecursiveHelper

    Parameters
    ----------

    dd : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QReadWriteLock::destroyRecursiveHelper(void *a0)
    dd = CuteMixin._memoryOf(dd, None, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN14QReadWriteLock22destroyRecursiveHelperEPv',
        dd[0],
    )

  @staticmethod
  def initRecursiveInline() -> Optional[QReadWriteLockPrivate]:
    """
    Calls Qt's 'QReadWriteLockPrivate
    *QReadWriteLock::initRecursiveInline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#initRecursiveInline

    Returns
    -------

    Optional[QReadWriteLockPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QReadWriteLockPrivate *QReadWriteLock::initRecursiveInline()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QReadWriteLock19initRecursiveInlineEv',
    )
    from . import QReadWriteLockPrivate
    return QReadWriteLockPrivate._cuteAt(address)

  @staticmethod
  @overload(QReadWriteLockPrivate)
  @overload(NoneType)
  def destroyRecursiveInline(d: Optional[QReadWriteLockPrivate]) -> None:
    """
    Calls Qt's 'void
    QReadWriteLock::destroyRecursiveInline(QReadWriteLockPrivate *d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#destroyRecursiveInline

    Parameters
    ----------

    d : Optional[QReadWriteLockPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QReadWriteLock::destroyRecursiveInline(QReadWriteLockPrivate *d)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QReadWriteLock22destroyRecursiveInlineEP21QReadWriteLoc'
        'kPrivate',
        CuteMixin._addressOf(d),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QReadWriteLock'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(RecursionMode)
  def __init__(
      self,
      recursionMode: RecursionMode = RecursionMode.NonRecursive,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QReadWriteLock::QReadWriteLock(RecursionMode recursionMode)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qreadwritelock.html#QReadWriteLock

    Parameters
    ----------

    recursionMode : RecursionMode
      Passed on as its number. May be left out, as in Qt: it is then
      RecursionMode.NonRecursive.
    """
    #  QReadWriteLock::QReadWriteLock(RecursionMode recursionMode)
    self._noteCreation(QReadWriteLock, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QReadWriteLockC1ENS_13RecursionModeE',
        recursionMode.value,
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

  @overload(int)
  def tryLockForRead(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QReadWriteLock::tryLockForRead(int timeout)'.

    Qt's own words: https://doc.qt.io/qt-6/qreadwritelock.html#tryLockForRead

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QReadWriteLock::tryLockForRead(int timeout)
    return self.uglySide.call(
        'ritual_ZN14QReadWriteLock14tryLockForReadEi', timeout,
    )

  @overload(int)
  def tryLockForWrite(self, timeout: int) -> bool:
    """
    Calls Qt's 'bool QReadWriteLock::tryLockForWrite(int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qreadwritelock.html#tryLockForWrite

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  bool QReadWriteLock::tryLockForWrite(int timeout)
    return self.uglySide.call(
        'ritual_ZN14QReadWriteLock15tryLockForWriteEi', timeout,
    )
