"""
QThreadPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QThreadPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from . import QObjectPrivate, QThread

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBindingStatus, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QThreadPrivate(QObjectPrivate):
  """
  The cute side of Qt's QThreadPrivate: a plain Python object standing in
  front of one C++ QThreadPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QThreadPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QThreadPrivate that has a ritual and that Python can
  call so far, 9 names in all: 'q_func', 'threadId', 'wakeAll', 'cleanup',
  'ref', 'deref', 'bindingStatus', 'addObjectWithPendingBindingStatusChange',
  'removeObjectWithPendingBindingStatusChange'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QThreadPrivate that Python can read are attributes, 11 in
  all: 'quitLockRef', 'threadState', 'exited', 'terminated', 'waiters',
  'returnCode', 'stackSize', 'priority', 'serviceLevel', 'data',
  'objectName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QThread *QThreadPrivate::q_func() const': takes in Python
    what 'QThread *QThreadPrivate::q_func()' takes.

  What has no ritual
  ------------------

  8 of the 18 functions Qt declares: 8 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QThreadPrivate is created at the first use, not by
    'QThreadPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QThreadPrivate.
  - Each name of Qt's QThreadPrivate that has no cute function yet,
    '__init__', 'createEventDispatcher', 'finish', 'setPriority',
    'setQualityOfServiceLevel', 'start', 'wait', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QThreadPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum):
    """
    The enum 'QThreadPrivate::State' of Qt, with the 4 names Qt gives in it.
    """

    NotStarted = Kee[int](0)
    Running = Kee[int](1)
    Finishing = Kee[int](2)
    Finished = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QThreadPrivate'

  #  A C++ QThreadPrivate Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QThreadPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QThreadPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  quitLockRef = Field()
  threadState = Field()
  exited = Field()
  terminated = Field()
  waiters = Field()
  returnCode = Field()
  stackSize = Field()
  priority = Field()
  serviceLevel = Field()
  data = Field()
  objectName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @quitLockRef.GET
  def _getQuitLockRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QThreadPrivate::quitLockRef' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QThreadPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QThreadPrivate::quitLockRef
    address = self.uglySide.call('ritual_get_14QThreadPrivate11quitLockRef')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @threadState.GET
  def _getThreadState(self) -> State:
    """
    Reads Qt's data member 'QThreadPrivate::State
    QThreadPrivate::threadState'.
    """
    #  reads the data member State QThreadPrivate::threadState
    return QThreadPrivate.State(self.uglySide.call(
        'ritual_get_14QThreadPrivate11threadState',
    ))

  @exited.GET
  def _getExited(self) -> bool:
    """
    Reads Qt's data member 'bool QThreadPrivate::exited'.
    """
    #  reads the data member bool QThreadPrivate::exited
    return self.uglySide.call('ritual_get_14QThreadPrivate6exited')

  @terminated.GET
  def _getTerminated(self) -> bool:
    """
    Reads Qt's data member 'bool QThreadPrivate::terminated'.
    """
    #  reads the data member bool QThreadPrivate::terminated
    return self.uglySide.call('ritual_get_14QThreadPrivate10terminated')

  @waiters.GET
  def _getWaiters(self) -> int:
    """
    Reads Qt's data member 'int QThreadPrivate::waiters'.
    """
    #  reads the data member int QThreadPrivate::waiters
    return self.uglySide.call('ritual_get_14QThreadPrivate7waiters')

  @returnCode.GET
  def _getReturnCode(self) -> int:
    """
    Reads Qt's data member 'int QThreadPrivate::returnCode'.
    """
    #  reads the data member int QThreadPrivate::returnCode
    return self.uglySide.call('ritual_get_14QThreadPrivate10returnCode')

  @stackSize.GET
  def _getStackSize(self) -> int:
    """
    Reads Qt's data member 'uint QThreadPrivate::stackSize'.
    """
    #  reads the data member uint QThreadPrivate::stackSize
    return self.uglySide.call('ritual_get_14QThreadPrivate9stackSize')

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'std::underlying_type_t<QThread::Priority>
    QThreadPrivate::priority'.
    """
    #  reads the data member std::underlying_type_t<QThread::Priority>
    #      QThreadPrivate::priority
    return self.uglySide.call('ritual_get_14QThreadPrivate8priority')

  @serviceLevel.GET
  def _getServiceLevel(self) -> QThread.QualityOfService:
    """
    Reads Qt's data member 'QThread::QualityOfService
    QThreadPrivate::serviceLevel'.
    """
    #  reads the data member QThread::QualityOfService
    #      QThreadPrivate::serviceLevel
    return QThread.QualityOfService(self.uglySide.call(
        'ritual_get_14QThreadPrivate12serviceLevel',
    ))

  @data.GET
  def _getData(self) -> Optional[QThreadData]:
    """
    Reads Qt's data member 'QThreadData * QThreadPrivate::data'.
    """
    #  reads the data member QThreadData * QThreadPrivate::data
    address = self.uglySide.call('ritual_get_14QThreadPrivate4data')
    from . import QThreadData
    return QThreadData._cuteAt(address)

  @objectName.GET
  def _getObjectName(self) -> str:
    """
    Reads Qt's data member 'QString QThreadPrivate::objectName'.
    """
    #  reads the data member QString QThreadPrivate::objectName
    return self.uglySide.call('ritual_get_14QThreadPrivate10objectName')

  def threadId(self) -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QThreadPrivate::threadId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#threadId

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QThreadPrivate::threadId() const
    return self.uglySide.call('ritual_ZNK14QThreadPrivate8threadIdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @quitLockRef.SET
  def _setQuitLockRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QThreadPrivate::quitLockRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('quitLockRef', value, QAtomicInt)
    #  writes the data member QAtomicInt QThreadPrivate::quitLockRef
    self.uglySide.call(
        'ritual_set_14QThreadPrivate11quitLockRef', self._valueOf(value),
    )

  @threadState.SET
  def _setThreadState(self, value: State) -> None:
    """
    Writes Qt's data member 'QThreadPrivate::State
    QThreadPrivate::threadState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QThreadPrivate.State):
      raise TypeException('threadState', value, QThreadPrivate.State)
    #  writes the data member State QThreadPrivate::threadState
    self.uglySide.call(
        'ritual_set_14QThreadPrivate11threadState', value.value,
    )

  @exited.SET
  def _setExited(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QThreadPrivate::exited'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exited', value, bool)
    #  writes the data member bool QThreadPrivate::exited
    self.uglySide.call('ritual_set_14QThreadPrivate6exited', value)

  @terminated.SET
  def _setTerminated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QThreadPrivate::terminated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('terminated', value, bool)
    #  writes the data member bool QThreadPrivate::terminated
    self.uglySide.call('ritual_set_14QThreadPrivate10terminated', value)

  @waiters.SET
  def _setWaiters(self, value: int) -> None:
    """
    Writes Qt's data member 'int QThreadPrivate::waiters'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('waiters', value, int)
    #  writes the data member int QThreadPrivate::waiters
    self.uglySide.call('ritual_set_14QThreadPrivate7waiters', value)

  @returnCode.SET
  def _setReturnCode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QThreadPrivate::returnCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('returnCode', value, int)
    #  writes the data member int QThreadPrivate::returnCode
    self.uglySide.call('ritual_set_14QThreadPrivate10returnCode', value)

  @stackSize.SET
  def _setStackSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QThreadPrivate::stackSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stackSize', value, int)
    #  writes the data member uint QThreadPrivate::stackSize
    self.uglySide.call('ritual_set_14QThreadPrivate9stackSize', value)

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'std::underlying_type_t<QThread::Priority>
    QThreadPrivate::priority'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member std::underlying_type_t<QThread::Priority>
    #      QThreadPrivate::priority
    self.uglySide.call('ritual_set_14QThreadPrivate8priority', value)

  @serviceLevel.SET
  def _setServiceLevel(self, value: QThread.QualityOfService) -> None:
    """
    Writes Qt's data member 'QThread::QualityOfService
    QThreadPrivate::serviceLevel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QThread.QualityOfService):
      raise TypeException('serviceLevel', value, QThread.QualityOfService)
    #  writes the data member QThread::QualityOfService
    #      QThreadPrivate::serviceLevel
    self.uglySide.call(
        'ritual_set_14QThreadPrivate12serviceLevel', value.value,
    )

  @data.SET
  def _setData(self, value: QThreadData) -> None:
    """
    Writes Qt's data member 'QThreadData * QThreadPrivate::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QThreadData
    if not isinstance(value, (QThreadData, NoneType)):
      raise TypeException('data', value, QThreadData, NoneType)
    #  writes the data member QThreadData * QThreadPrivate::data
    self.uglySide.call(
        'ritual_set_14QThreadPrivate4data', self._addressOf(value),
    )

  @objectName.SET
  def _setObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QThreadPrivate::objectName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('objectName', value, str)
    #  writes the data member QString QThreadPrivate::objectName
    self.uglySide.call('ritual_set_14QThreadPrivate10objectName', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QThreadPrivate::QThreadPrivate(QThreadData *d)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.__init__' has no cute function yet. Qt's "
        "'QThreadPrivate::QThreadPrivate(QThreadData *d)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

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

  def q_func(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread *QThreadPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#q_func

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QThreadPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QThreadPrivate6q_funcEv')
    return QThread._cuteAt(address)

  def wakeAll(self) -> None:
    """
    Calls Qt's 'void QThreadPrivate::wakeAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#wakeAll
    """
    #  void QThreadPrivate::wakeAll()
    self.uglySide.call('ritual_ZN14QThreadPrivate7wakeAllEv')

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QThreadPrivate::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#cleanup
    """
    #  void QThreadPrivate::cleanup()
    self.uglySide.call('ritual_ZN14QThreadPrivate7cleanupEv')

  def ref(self) -> None:
    """
    Calls Qt's 'void QThreadPrivate::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#ref
    """
    #  void QThreadPrivate::ref()
    self.uglySide.call('ritual_ZN14QThreadPrivate3refEv')

  def deref(self) -> None:
    """
    Calls Qt's 'void QThreadPrivate::deref()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#deref
    """
    #  void QThreadPrivate::deref()
    self.uglySide.call('ritual_ZN14QThreadPrivate5derefEv')

  def bindingStatus(self) -> Optional[QBindingStatus]:
    """
    Calls Qt's 'QBindingStatus *QThreadPrivate::bindingStatus()'.

    Qt's own words: https://doc.qt.io/qt-6/qthreadprivate.html#bindingStatus

    Returns
    -------

    Optional[QBindingStatus]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBindingStatus *QThreadPrivate::bindingStatus()
    address = self.uglySide.call(
        'ritual_ZN14QThreadPrivate13bindingStatusEv',
    )
    from . import QBindingStatus
    return QBindingStatus._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def addObjectWithPendingBindingStatusChange(
      self,
      obj: Optional[QObject],
  ) -> Optional[QBindingStatus]:
    """
    Calls Qt's 'QBindingStatus
    *QThreadPrivate::addObjectWithPendingBindingStatusChange(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qthreadprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QBindingStatus]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBindingStatus
    #      *QThreadPrivate::addObjectWithPendingBindingStatusChange(QObject
    #      *obj)
    address = self.uglySide.call(
        'ritual_ZN14QThreadPrivate39addObjectWithPendingBindingStatusChange'
        'EP7QObject',
        self._addressOf(obj, 'QObject'),
    )
    from . import QBindingStatus
    return QBindingStatus._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def removeObjectWithPendingBindingStatusChange(
      self,
      obj: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QThreadPrivate::removeObjectWithPendingBindingStatusChange(QObject
    *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qthreadprivate.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QThreadPrivate::removeObjectWithPendingBindingStatusChange(QObject
    #      *obj)
    self.uglySide.call(
        'ritual_ZN14QThreadPrivate42removeObjectWithPendingBindingStatusCha'
        'ngeEP7QObject',
        self._addressOf(obj, 'QObject'),
    )

  @staticmethod
  def createEventDispatcher(*__, **_) -> Never:
    """
    Qt's 'QAbstractEventDispatcher
    *QThreadPrivate::createEventDispatcher(QThreadData *data)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.createEventDispatcher' has no cute function yet. "
        "Qt's 'QAbstractEventDispatcher "
        "*QThreadPrivate::createEventDispatcher(QThreadData *data)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def finish(*__, **_) -> Never:
    """
    Qt's 'void QThreadPrivate::finish(bool a0)': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.finish' has no cute function yet. Qt's 'void "
        "QThreadPrivate::finish(bool a0)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setPriority(*__, **_) -> Never:
    """
    Qt's 'void QThreadPrivate::setPriority(QThread::Priority prio)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.setPriority' has no cute function yet. Qt's 'void "
        "QThreadPrivate::setPriority(QThread::Priority prio)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setQualityOfServiceLevel(*__, **_) -> Never:
    """
    Qt's 'void
    QThreadPrivate::setQualityOfServiceLevel(QThread::QualityOfService
    qosLevel)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.setQualityOfServiceLevel' has no cute function "
        "yet. Qt's 'void "
        "QThreadPrivate::setQualityOfServiceLevel(QThread::QualityOfService "
        "qosLevel)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void *QThreadPrivate::start(void *arg)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.start' has no cute function yet. Qt's 'void "
        "*QThreadPrivate::start(void *arg)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def wait(*__, **_) -> Never:
    """
    Qt's 'bool QThreadPrivate::wait(QMutexLocker<QMutex> &locker,
    QDeadlineTimer deadline)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QThreadPrivate.wait' has no cute function yet. Qt's 'bool "
        "QThreadPrivate::wait(QMutexLocker<QMutex> &locker, QDeadlineTimer "
        "deadline)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
