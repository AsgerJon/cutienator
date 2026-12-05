"""
QSystemSemaphorePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsystemsemaphore_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSystemSemaphorePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QNativeIpcKey, QSystemSemaphore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLatin1String = WAIT['QLatin1String']


class QSystemSemaphorePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSystemSemaphorePrivate: a plain Python object
  standing in front of one C++ QSystemSemaphorePrivate.

  What exists
  -----------

  Every function of Qt's QSystemSemaphorePrivate that has a ritual and that
  Python can call so far, 7 names in all: 'setUnixErrorString', 'setError',
  'clearError', 'constructBackend', 'destructBackend', 'handle',
  'cleanHandle'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSystemSemaphorePrivate that Python can read are
  attributes, 4 in all: 'nativeKey', 'errorString', 'initialValue', 'error';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSystemSemaphorePrivate::~QSystemSemaphorePrivate()': the
    destructor: Python never removes a C++ QSystemSemaphorePrivate.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 1 a template; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QSystemSemaphoreSystemV.

  What to expect
  --------------

  - The C++ QSystemSemaphorePrivate is created at the first use, not by
    'QSystemSemaphorePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSystemSemaphorePrivate.
  - Each name of Qt's QSystemSemaphorePrivate that has no cute function yet,
    'modifySemaphore', 'setWindowsErrorString', 'visit', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSystemSemaphorePrivate, each a class in
  #  here as in C++.

  class Backend(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSystemSemaphorePrivate::Backend: a plain Python
    object standing in front of one C++ QSystemSemaphorePrivate::Backend.

    What exists
    -----------

    No function of Qt's QSystemSemaphorePrivate::Backend yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QSystemSemaphorePrivate::Backend that Python can read are attributes, 3
    in all: 'posix', 'sysv', 'win32'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSystemSemaphorePrivate::Backend::~Backend()': the destructor:
      Python never removes a C++ QSystemSemaphorePrivate::Backend.

    What to expect
    --------------

    - The C++ QSystemSemaphorePrivate::Backend is created at the first use,
      not by 'QSystemSemaphorePrivate::Backend(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QSystemSemaphorePrivate::Backend.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSystemSemaphorePrivate::Backend'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSystemSemaphorePrivate::Backend, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    posix = Field()
    sysv = Field()
    win32 = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @posix.GET
    def _getPosix(self) -> QSystemSemaphorePosix:
      """
      Reads Qt's data member 'QSystemSemaphorePosix
      QSystemSemaphorePrivate::Backend::posix' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSystemSemaphorePrivate::Backend. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSystemSemaphorePosix
      #      QSystemSemaphorePrivate::Backend::posix
      address = self.uglySide.call(
          'ritual_get_23QSystemSemaphorePrivate7Backend5posix',
      )
      from . import QSystemSemaphorePosix
      return QSystemSemaphorePosix._cuteInside(address, self)

    @sysv.GET
    def _getSysv(self) -> QSystemSemaphoreSystemV:
      """
      Reads Qt's data member 'QSystemSemaphoreSystemV
      QSystemSemaphorePrivate::Backend::sysv' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSystemSemaphorePrivate::Backend. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSystemSemaphoreSystemV
      #      QSystemSemaphorePrivate::Backend::sysv
      address = self.uglySide.call(
          'ritual_get_23QSystemSemaphorePrivate7Backend4sysv',
      )
      from . import QSystemSemaphoreSystemV
      return QSystemSemaphoreSystemV._cuteInside(address, self)

    @win32.GET
    def _getWin32(self) -> QSystemSemaphoreWin32:
      """
      Reads Qt's data member 'QSystemSemaphoreWin32
      QSystemSemaphorePrivate::Backend::win32' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSystemSemaphorePrivate::Backend. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSystemSemaphoreWin32
      #      QSystemSemaphorePrivate::Backend::win32
      address = self.uglySide.call(
          'ritual_get_23QSystemSemaphorePrivate7Backend5win32',
      )
      from . import QSystemSemaphoreWin32
      return QSystemSemaphoreWin32._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @posix.SET
    def _setPosix(self, value: QSystemSemaphorePosix) -> None:
      """
      Writes Qt's data member 'QSystemSemaphorePosix
      QSystemSemaphorePrivate::Backend::posix'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSystemSemaphorePosix
      if not isinstance(value, QSystemSemaphorePosix):
        raise TypeException('posix', value, QSystemSemaphorePosix)
      #  writes the data member QSystemSemaphorePosix
      #      QSystemSemaphorePrivate::Backend::posix
      self.uglySide.call(
          'ritual_set_23QSystemSemaphorePrivate7Backend5posix',
          self._valueOf(value),
      )

    @sysv.SET
    def _setSysv(self, value: QSystemSemaphoreSystemV) -> None:
      """
      Writes Qt's data member 'QSystemSemaphoreSystemV
      QSystemSemaphorePrivate::Backend::sysv'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSystemSemaphoreSystemV
      if not isinstance(value, QSystemSemaphoreSystemV):
        raise TypeException('sysv', value, QSystemSemaphoreSystemV)
      #  writes the data member QSystemSemaphoreSystemV
      #      QSystemSemaphorePrivate::Backend::sysv
      self.uglySide.call(
          'ritual_set_23QSystemSemaphorePrivate7Backend4sysv',
          self._valueOf(value),
      )

    @win32.SET
    def _setWin32(self, value: QSystemSemaphoreWin32) -> None:
      """
      Writes Qt's data member 'QSystemSemaphoreWin32
      QSystemSemaphorePrivate::Backend::win32'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSystemSemaphoreWin32
      if not isinstance(value, QSystemSemaphoreWin32):
        raise TypeException('win32', value, QSystemSemaphoreWin32)
      #  writes the data member QSystemSemaphoreWin32
      #      QSystemSemaphorePrivate::Backend::win32
      self.uglySide.call(
          'ritual_set_23QSystemSemaphorePrivate7Backend5win32',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSystemSemaphorePrivate::Backend::Backend()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsystemsemaphoreprivate-backend.html#Backend
      """
      #  QSystemSemaphorePrivate::Backend::Backend()
      self._noteCreation(
          QSystemSemaphorePrivate.Backend, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QSystemSemaphorePrivate7BackendC1Ev',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSystemSemaphorePrivate'

  #  What C++ makes a QSystemSemaphorePrivate of, unasked, where a
  #  QSystemSemaphorePrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSystemSemaphorePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QNativeIpcKey.Type',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSystemSemaphorePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nativeKey = Field()
  errorString = Field()
  initialValue = Field()
  error = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nativeKey.GET
  def _getNativeKey(self) -> QNativeIpcKey:
    """
    Reads Qt's data member 'QNativeIpcKey QSystemSemaphorePrivate::nativeKey'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSystemSemaphorePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNativeIpcKey QSystemSemaphorePrivate::nativeKey
    address = self.uglySide.call(
        'ritual_get_23QSystemSemaphorePrivate9nativeKey',
    )
    return QNativeIpcKey._cuteInside(address, self)

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QSystemSemaphorePrivate::errorString'.
    """
    #  reads the data member QString QSystemSemaphorePrivate::errorString
    return self.uglySide.call(
        'ritual_get_23QSystemSemaphorePrivate11errorString',
    )

  @initialValue.GET
  def _getInitialValue(self) -> int:
    """
    Reads Qt's data member 'int QSystemSemaphorePrivate::initialValue'.
    """
    #  reads the data member int QSystemSemaphorePrivate::initialValue
    return self.uglySide.call(
        'ritual_get_23QSystemSemaphorePrivate12initialValue',
    )

  @error.GET
  def _getError(self) -> QSystemSemaphore.SystemSemaphoreError:
    """
    Reads Qt's data member 'QSystemSemaphore::SystemSemaphoreError
    QSystemSemaphorePrivate::error'.
    """
    #  reads the data member QSystemSemaphore::SystemSemaphoreError
    #      QSystemSemaphorePrivate::error
    return QSystemSemaphore.SystemSemaphoreError(self.uglySide.call(
        'ritual_get_23QSystemSemaphorePrivate5error',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nativeKey.SET
  def _setNativeKey(self, value: QNativeIpcKey) -> None:
    """
    Writes Qt's data member 'QNativeIpcKey
    QSystemSemaphorePrivate::nativeKey'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QNativeIpcKey):
      raise TypeException('nativeKey', value, QNativeIpcKey)
    #  writes the data member QNativeIpcKey
    #      QSystemSemaphorePrivate::nativeKey
    self.uglySide.call(
        'ritual_set_23QSystemSemaphorePrivate9nativeKey',
        self._valueOf(value),
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSystemSemaphorePrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QSystemSemaphorePrivate::errorString
    self.uglySide.call(
        'ritual_set_23QSystemSemaphorePrivate11errorString', value,
    )

  @initialValue.SET
  def _setInitialValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSystemSemaphorePrivate::initialValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('initialValue', value, int)
    #  writes the data member int QSystemSemaphorePrivate::initialValue
    self.uglySide.call(
        'ritual_set_23QSystemSemaphorePrivate12initialValue', value,
    )

  @error.SET
  def _setError(self, value: QSystemSemaphore.SystemSemaphoreError) -> None:
    """
    Writes Qt's data member 'QSystemSemaphore::SystemSemaphoreError
    QSystemSemaphorePrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSystemSemaphore.SystemSemaphoreError):
      raise TypeException(
          'error', value, QSystemSemaphore.SystemSemaphoreError)
    #  writes the data member QSystemSemaphore::SystemSemaphoreError
    #      QSystemSemaphorePrivate::error
    self.uglySide.call(
        'ritual_set_23QSystemSemaphorePrivate5error', value.value,
    )

  @overload(QLatin1String)
  def setUnixErrorString(self, function: QLatin1String) -> None:
    """
    Calls Qt's 'void
    QSystemSemaphorePrivate::setUnixErrorString(QLatin1StringView function)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#setUnixErrorString

    Parameters
    ----------

    function : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QSystemSemaphorePrivate::setUnixErrorString(QLatin1StringView
    #      function)
    self.uglySide.call(
        'ritual_ZN23QSystemSemaphorePrivate18setUnixErrorStringE13QLatin1St'
        'ring',
        self._valueOf(function),
    )

  @overload(QSystemSemaphore.SystemSemaphoreError, str)
  def setError(
      self,
      e: QSystemSemaphore.SystemSemaphoreError,
      message: str,
  ) -> None:
    """
    Calls Qt's 'void
    QSystemSemaphorePrivate::setError(QSystemSemaphore::SystemSemaphoreError
    e, const QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#setError

    Parameters
    ----------

    e : QSystemSemaphore.SystemSemaphoreError
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSystemSemaphorePrivate::setError(QSystemSemaphore::
    #      SystemSemaphoreError e, const QString &message)
    self.uglySide.call(
        'ritual_ZN23QSystemSemaphorePrivate8setErrorEN16QSystemSemaphore20S'
        'ystemSemaphoreErrorERK7QString',
        e.value, message,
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

  @overload(QNativeIpcKey.Type)
  def __init__(self, type: QNativeIpcKey.Type) -> None:
    """
    Notes what was given, for Qt's
    'QSystemSemaphorePrivate::QSystemSemaphorePrivate(QNativeIpcKey::Type
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html

    Parameters
    ----------

    type : QNativeIpcKey.Type
      Passed on as its number.
    """
    #  QSystemSemaphorePrivate::QSystemSemaphorePrivate(QNativeIpcKey::Type
    #      type)
    self._noteCreation(QSystemSemaphorePrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN23QSystemSemaphorePrivateC1EN13QNativeIpcKey4TypeE',
        type.value,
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

  def clearError(self) -> None:
    """
    Calls Qt's 'void QSystemSemaphorePrivate::clearError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#clearError
    """
    #  void QSystemSemaphorePrivate::clearError()
    self.uglySide.call('ritual_ZN23QSystemSemaphorePrivate10clearErrorEv')

  def constructBackend(self) -> None:
    """
    Calls Qt's 'void QSystemSemaphorePrivate::constructBackend()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#constructBackend
    """
    #  void QSystemSemaphorePrivate::constructBackend()
    self.uglySide.call(
        'ritual_ZN23QSystemSemaphorePrivate16constructBackendEv',
    )

  def destructBackend(self) -> None:
    """
    Calls Qt's 'void QSystemSemaphorePrivate::destructBackend()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#destructBackend
    """
    #  void QSystemSemaphorePrivate::destructBackend()
    self.uglySide.call(
        'ritual_ZN23QSystemSemaphorePrivate15destructBackendEv',
    )

  @overload(QSystemSemaphore.AccessMode)
  def handle(self, mode: QSystemSemaphore.AccessMode) -> None:
    """
    Calls Qt's 'void
    QSystemSemaphorePrivate::handle(QSystemSemaphore::AccessMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#handle

    Parameters
    ----------

    mode : QSystemSemaphore.AccessMode
      Passed on as its number.
    """
    #  void QSystemSemaphorePrivate::handle(QSystemSemaphore::AccessMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN23QSystemSemaphorePrivate6handleEN16QSystemSemaphore10Acc'
        'essModeE',
        mode.value,
    )

  def cleanHandle(self) -> None:
    """
    Calls Qt's 'void QSystemSemaphorePrivate::cleanHandle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphoreprivate.html#cleanHandle
    """
    #  void QSystemSemaphorePrivate::cleanHandle()
    self.uglySide.call('ritual_ZN23QSystemSemaphorePrivate11cleanHandleEv')

  @staticmethod
  def modifySemaphore(*__, **_) -> Never:
    """
    Qt's 'bool QSystemSemaphorePrivate::modifySemaphore(int count)': leans on
    'QSystemSemaphoreSystemV::modifySemaphore(QSystemSemaphorePrivate*,
    int)', which Qt's source does not mark for use from outside Qt and has no
    code for that could be taken.
    """
    raise NotImplementedError(
        "'QSystemSemaphorePrivate.modifySemaphore' has no cute function "
        "yet. Qt's 'bool QSystemSemaphorePrivate::modifySemaphore(int "
        "count)': leans on "
        "'QSystemSemaphoreSystemV::modifySemaphore(QSystemSemaphorePrivate*,"
        " int)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setWindowsErrorString(*__, **_) -> Never:
    """
    Qt's 'void
    QSystemSemaphorePrivate::setWindowsErrorString(QLatin1StringView
    function)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'BOOL'.
    """
    raise NotImplementedError(
        "'QSystemSemaphorePrivate.setWindowsErrorString' has no cute "
        "function yet. Qt's 'void "
        "QSystemSemaphorePrivate::setWindowsErrorString(QLatin1StringView "
        "function)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'BOOL'.")

  @staticmethod
  def visit(*__, **_) -> Never:
    """
    Qt's 'QSystemSemaphorePrivate::visit': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QSystemSemaphorePrivate.visit' has no cute function yet. Qt's "
        "'QSystemSemaphorePrivate::visit': a template: a pattern and no "
        "single function.")
