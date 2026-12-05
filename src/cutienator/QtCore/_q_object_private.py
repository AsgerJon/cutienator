"""
QObjectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QObjectPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QtPrivate_6_12_0, QList, QMetaObject, QObjectData
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QBindingStatus, QDebug, QMetaMethod, QMetaProperty, QObject
  from . import QThreadData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBindingStatus = WAIT['QBindingStatus']
  QDebug = WAIT['QDebug']
  QMetaMethod = WAIT['QMetaMethod']
  QMetaProperty = WAIT['QMetaProperty']
  QObject = WAIT['QObject']
  QThreadData = WAIT['QThreadData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObjectPrivate(QObjectData):
  """
  The cute side of Qt's QObjectPrivate: a plain Python object standing in
  front of one C++ QObjectPrivate.

  It is built on the cute 'QObjectData', as Qt's QObjectPrivate is built on
  Qt's QObjectData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QObjectPrivate that has a ritual and that Python can
  call so far, 25 names in all: 'q_func', 'ensureExtraData',
  'setObjectNameWithoutBindings', 'deleteChildren', 'clearBindingStorage',
  'setParent_helper', 'moveToThread_helper', 'setThreadData_helper',
  'receiverList', 'ensureConnectionData', 'addConnection', 'get',
  'deleteInOwnThread', 'signalIndex', 'isSignalConnected',
  'maybeSignalConnected', 'isDeclarativeSignalConnected', 'connectNotify',
  'disconnectNotify', 'reinitBindingStorageAfterThreadMove', 'connectImpl',
  'connect', 'disconnect', 'writeToDebugStream',
  'getPropertyAdaptorSlotObject'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QObjectPrivate that Python can read
  are attributes, 1 in all: 'extraData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QObject *QObjectPrivate::q_func() const': takes in Python
    what 'QObject *QObjectPrivate::q_func()' takes.
  - Qt's 'QObjectPrivate::~QObjectPrivate()': the destructor: Python never
    removes a C++ QObjectPrivate.
  - Qt's 'const QObjectPrivate *QObjectPrivate::get(const QObject *o)': takes
    in Python what 'QObjectPrivate *QObjectPrivate::get(QObject *o)' takes.
  - Qt's 'std::string QObjectPrivate::flagsForDumping() const': gives a type
    Python has no way to take yet.

  What has no ritual
  ------------------

  3 of the 35 functions Qt declares: 2 a template; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QObjectPrivate is created at the first use, not by
    'QObjectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObjectPrivate.
  - Each name of Qt's QObjectPrivate that has no cute function yet,
    'flagsForDumping', 'removeConnection', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QObjectPrivate, each a class in here as in
  #  C++.

  class Connection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::Connection: a plain Python object
    standing in front of one C++ QObjectPrivate::Connection.

    What exists
    -----------

    Every function of Qt's QObjectPrivate::Connection that has a ritual and
    that Python can call so far, 3 names in all: 'method', 'ref',
    'freeSlotObject'. It can be made from Python, in 2 ways; see '__init__'.
    The data members of Qt's QObjectPrivate::Connection that Python can read
    are attributes, 11 in all: 'prev', 'prevConnectionList', 'sender',
    'ref_', 'method_offset', 'method_relative', 'signal_index',
    'connectionType', 'isSlotObject', 'ownArgumentTypes', 'isSingleShot'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'writes the data member Connection **
      QObjectPrivate::Connection::prev': a data member of a type Python has
      no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 leans on
    'QObjectPrivate.

    What to expect
    --------------

    - The C++ QObjectPrivate::Connection is created at the first use, not by
      'QObjectPrivate::Connection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QObjectPrivate::Connection.
    - Each name of Qt's QObjectPrivate::Connection that has no cute function
      yet, 'deref', holds a function that raises 'NotImplementedError', and
      its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::Connection'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::Connection, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    prev = Field()
    prevConnectionList = Field()
    sender = Field()
    ref_ = Field()
    method_offset = Field()
    method_relative = Field()
    signal_index = Field()
    connectionType = Field()
    isSlotObject = Field()
    ownArgumentTypes = Field()
    isSingleShot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prev.GET
    def _getPrev(self) -> Optional[int]:
      """
      Reads Qt's data member 'QObjectPrivate::Connection **
      QObjectPrivate::Connection::prev'.
      """
      #  reads the data member Connection ** QObjectPrivate::Connection::prev
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection4prev',
      )

    @prevConnectionList.GET
    def _getPrevConnectionList(self) -> Optional[QObjectPrivate.Connection]:
      """
      Reads Qt's data member 'QObjectPrivate::Connection *
      QObjectPrivate::Connection::prevConnectionList'.
      """
      #  reads the data member Connection *
      #      QObjectPrivate::Connection::prevConnectionList
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection18prevConnectionList',
      )
      return QObjectPrivate.Connection._cuteAt(address)

    @sender.GET
    def _getSender(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject * QObjectPrivate::Connection::sender'.
      """
      #  reads the data member QObject * QObjectPrivate::Connection::sender
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection6sender',
      )
      from . import QObject
      return QObject._cuteAt(address)

    @ref_.GET
    def _getRef_(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt QObjectPrivate::Connection::ref_' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QObjectPrivate::Connection. It keeps this
      object alive while it is held.
      """
      #  reads the data member QAtomicInt QObjectPrivate::Connection::ref_
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection4ref_',
      )
      from . import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    @method_offset.GET
    def _getMethod_offset(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::method_offset'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::method_offset
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection13method_offset',
      )

    @method_relative.GET
    def _getMethod_relative(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::method_relative'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::method_relative
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection15method_relative',
      )

    @signal_index.GET
    def _getSignal_index(self) -> int:
      """
      Reads Qt's data member 'int QObjectPrivate::Connection::signal_index'.
      """
      #  reads the data member int QObjectPrivate::Connection::signal_index
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection12signal_index',
      )

    @connectionType.GET
    def _getConnectionType(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::connectionType'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::connectionType
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection14connectionType',
      )

    @isSlotObject.GET
    def _getIsSlotObject(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::isSlotObject'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::isSlotObject
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection12isSlotObject',
      )

    @ownArgumentTypes.GET
    def _getOwnArgumentTypes(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::ownArgumentTypes'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::ownArgumentTypes
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection16ownArgumentTypes',
      )

    @isSingleShot.GET
    def _getIsSingleShot(self) -> int:
      """
      Reads Qt's data member 'ushort
      QObjectPrivate::Connection::isSingleShot'.
      """
      #  reads the data member ushort
      #      QObjectPrivate::Connection::isSingleShot
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate10Connection12isSingleShot',
      )

    def method(self) -> int:
      """
      Calls Qt's 'int QObjectPrivate::Connection::method() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connection.html#method
      """
      #  int QObjectPrivate::Connection::method() const
      return self.uglySide.call(
          'ritual_ZNK14QObjectPrivate10Connection6methodEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevConnectionList.SET
    def _setPrevConnectionList(
        self,
        value: QObjectPrivate.Connection,
    ) -> None:
      """
      Writes Qt's data member 'QObjectPrivate::Connection *
      QObjectPrivate::Connection::prevConnectionList'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QObjectPrivate.Connection, NoneType)):
        raise TypeException(
            'prevConnectionList', value, QObjectPrivate.Connection, NoneType)
      #  writes the data member Connection *
      #      QObjectPrivate::Connection::prevConnectionList
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection18prevConnectionList',
          self._addressOf(value),
      )

    @sender.SET
    def _setSender(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject * QObjectPrivate::Connection::sender'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('sender', value, QObject, NoneType)
      #  writes the data member QObject * QObjectPrivate::Connection::sender
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection6sender',
          self._addressOf(value, 'QObject'),
      )

    @ref_.SET
    def _setRef_(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt QObjectPrivate::Connection::ref_'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('ref_', value, QAtomicInt)
      #  writes the data member QAtomicInt QObjectPrivate::Connection::ref_
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection4ref_',
          self._valueOf(value),
      )

    @method_offset.SET
    def _setMethod_offset(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::method_offset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('method_offset', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::method_offset
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection13method_offset', value,
      )

    @method_relative.SET
    def _setMethod_relative(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::method_relative'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('method_relative', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::method_relative
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection15method_relative', value,
      )

    @signal_index.SET
    def _setSignal_index(self, value: int) -> None:
      """
      Writes Qt's data member 'int QObjectPrivate::Connection::signal_index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('signal_index', value, int)
      #  writes the data member int QObjectPrivate::Connection::signal_index
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection12signal_index', value,
      )

    @connectionType.SET
    def _setConnectionType(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::connectionType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('connectionType', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::connectionType
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection14connectionType', value,
      )

    @isSlotObject.SET
    def _setIsSlotObject(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::isSlotObject'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isSlotObject', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::isSlotObject
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection12isSlotObject', value,
      )

    @ownArgumentTypes.SET
    def _setOwnArgumentTypes(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::ownArgumentTypes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ownArgumentTypes', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::ownArgumentTypes
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection16ownArgumentTypes', value,
      )

    @isSingleShot.SET
    def _setIsSingleShot(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QObjectPrivate::Connection::isSingleShot'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isSingleShot', value, int)
      #  writes the data member ushort
      #      QObjectPrivate::Connection::isSingleShot
      self.uglySide.call(
          'ritual_set_14QObjectPrivate10Connection12isSingleShot', value,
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
      'QObjectPrivate::Connection::Connection()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connection.html#Connection
      """
      #  QObjectPrivate::Connection::Connection()
      self._noteCreation(QObjectPrivate.Connection, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QObjectPrivate10ConnectionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.Connection) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::Connection::Connection(const
      QObjectPrivate::Connection &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connection.html#Connection

      Parameters
      ----------

      other : QObjectPrivate.Connection
        Passed on as a value: Qt reads the C++ QObjectPrivate::Connection,
        which stays Python's own.
      """
      #  QObjectPrivate::Connection::Connection(const
      #      QObjectPrivate::Connection &other)
      self._noteCreation(QObjectPrivate.Connection, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QObjectPrivate10ConnectionC1ERKS0_',
          self._valueOf(other),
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

    def ref(self) -> None:
      """
      Calls Qt's 'void QObjectPrivate::Connection::ref()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connection.html#ref
      """
      #  void QObjectPrivate::Connection::ref()
      self.uglySide.call('ritual_ZN14QObjectPrivate10Connection3refEv')

    def freeSlotObject(self) -> None:
      """
      Calls Qt's 'void QObjectPrivate::Connection::freeSlotObject()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connection.html#freeSlotObject
      """
      #  void QObjectPrivate::Connection::freeSlotObject()
      self.uglySide.call(
          'ritual_ZN14QObjectPrivate10Connection14freeSlotObjectEv',
      )

    @staticmethod
    def deref(*__, **_) -> Never:
      """
      Qt's 'void QObjectPrivate::Connection::deref()': leans on
      'QObjectPrivate::Connection::~Connection()', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QObjectPrivate.Connection.deref' has no cute function yet. Qt's "
          "'void QObjectPrivate::Connection::deref()': leans on "
          "'QObjectPrivate::Connection::~Connection()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

  class ConnectionData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::ConnectionData: a plain Python
    object standing in front of one C++ QObjectPrivate::ConnectionData.

    What exists
    -----------

    Every function of Qt's QObjectPrivate::ConnectionData that has a ritual
    and that Python can call so far, 2 names in all: 'resizeSignalVector',
    'signalVectorCount'. It can be made from Python, in 1 way; see
    '__init__'. The data members of Qt's QObjectPrivate::ConnectionData that
    Python can read are attributes, 1 in all: 'ref'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ConnectionList
      &QObjectPrivate::ConnectionData::connectionsForSignal(int signal)':
      gives 'QObjectPrivate::ConnectionList', which stands beside this class
      inside 'QObjectPrivate' and cannot be named from here.
    - Qt's 'reads the data member Connection *
      QObjectPrivate::ConnectionData::senders': gives
      'QObjectPrivate::Connection', which stands beside this class inside
      'QObjectPrivate' and cannot be named from here.
    - Qt's 'reads the data member Sender *
      QObjectPrivate::ConnectionData::currentSender': gives
      'QObjectPrivate::Sender', which stands beside this class inside
      'QObjectPrivate' and cannot be named from here.

    What has no ritual
    ------------------

    5 of the 9 functions Qt declares: 3 leans on 'QObjectPrivate; 1 Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file; 1 leans on 'QThreadData.

    What to expect
    --------------

    - The C++ QObjectPrivate::ConnectionData is created at the first use, not
      by 'QObjectPrivate::ConnectionData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QObjectPrivate::ConnectionData.
    - Each name of Qt's QObjectPrivate::ConnectionData that has no cute
      function yet, 'cleanOrphanedConnections',
      'cleanOrphanedConnectionsImpl', 'connectionsForSignal',
      'deleteOrphaned', 'removeConnection', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The enums Qt writes inside QObjectPrivate::ConnectionData, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class LockPolicy(CuteNum):
      """
      The enum 'QObjectPrivate::ConnectionData::LockPolicy' of Qt, with the 2
      names Qt gives in it.
      """

      NeedToLock = Kee[int](0)
      AlreadyLockedAndTemporarilyReleasingLock = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::ConnectionData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::ConnectionData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ref = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.GET
    def _getRef(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt QObjectPrivate::ConnectionData::ref'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QObjectPrivate::ConnectionData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QAtomicInt QObjectPrivate::ConnectionData::ref
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate14ConnectionData3ref',
      )
      from . import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    def signalVectorCount(self) -> int:
      """
      Calls Qt's 'int QObjectPrivate::ConnectionData::signalVectorCount()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectiondata.html
      """
      #  int QObjectPrivate::ConnectionData::signalVectorCount() const
      return self.uglySide.call(
          'ritual_ZNK14QObjectPrivate14ConnectionData17signalVectorCountEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.SET
    def _setRef(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt
      QObjectPrivate::ConnectionData::ref'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('ref', value, QAtomicInt)
      #  writes the data member QAtomicInt
      #      QObjectPrivate::ConnectionData::ref
      self.uglySide.call(
          'ritual_set_14QObjectPrivate14ConnectionData3ref',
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
      'QObjectPrivate::ConnectionData::ConnectionData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectiondata.html
      """
      #  QObjectPrivate::ConnectionData::ConnectionData()
      self._noteCreation(
          QObjectPrivate.ConnectionData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate14ConnectionDataC1Ev',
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

    @overload(int)
    def resizeSignalVector(self, size: int) -> None:
      """
      Calls Qt's 'void
      QObjectPrivate::ConnectionData::resizeSignalVector(size_t size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectiondata.html

      Parameters
      ----------

      size : int
        Passed on as it is.
      """
      #  void QObjectPrivate::ConnectionData::resizeSignalVector(size_t size)
      self.uglySide.call(
          'ritual_ZN14QObjectPrivate14ConnectionData18resizeSignalVectorEm',
          size,
      )

    @staticmethod
    def cleanOrphanedConnections(*__, **_) -> Never:
      """
      Qt's 'void
      QObjectPrivate::ConnectionData::cleanOrphanedConnections(QObject
      *sender, LockPolicy lockPolicy)': leans on
      'QObjectPrivate::ConnectionData::cleanOrphanedConnectionsImpl(QObject*,
      QObjectPrivate::ConnectionData::LockPolicy)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
      """
      raise NotImplementedError(
          "'QObjectPrivate.ConnectionData.cleanOrphanedConnections' has no "
          "cute function yet. Qt's 'void "
          "QObjectPrivate::ConnectionData::cleanOrphanedConnections(QObject "
          "*sender, LockPolicy lockPolicy)': leans on "
          "'QObjectPrivate::ConnectionData::cleanOrphanedConnectionsImpl(QOb"
          "ject*, QObjectPrivate::ConnectionData::LockPolicy)', which Qt's "
          "source does not mark for use from outside Qt and has no code for "
          "that could be taken.")

    @staticmethod
    def cleanOrphanedConnectionsImpl(*__, **_) -> Never:
      """
      Qt's 'void
      QObjectPrivate::ConnectionData::cleanOrphanedConnectionsImpl(QObject
      *sender, LockPolicy lockPolicy)': Qt's library has no name for it, and
      its code in Qt's source does not compile apart from its file: use of
      undeclared identifier 'signalSlotLock'.
      """
      raise NotImplementedError(
          "'QObjectPrivate.ConnectionData.cleanOrphanedConnectionsImpl' has "
          "no cute function yet. Qt's 'void "
          "QObjectPrivate::ConnectionData::cleanOrphanedConnectionsImpl(QObj"
          "ect *sender, LockPolicy lockPolicy)': Qt's library has no name "
          "for it, and its code in Qt's source does not compile apart from "
          "its file: use of undeclared identifier 'signalSlotLock'.")

    @staticmethod
    def connectionsForSignal(*__, **_) -> Never:
      """
      Qt's 'ConnectionList
      &QObjectPrivate::ConnectionData::connectionsForSignal(int signal)':
      gives 'QObjectPrivate::ConnectionList', which stands beside this class
      inside 'QObjectPrivate' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QObjectPrivate.ConnectionData.connectionsForSignal' has no cute "
          "function yet. Qt's 'ConnectionList "
          "&QObjectPrivate::ConnectionData::connectionsForSignal(int "
          "signal)': gives 'QObjectPrivate::ConnectionList', which stands "
          "beside this class inside 'QObjectPrivate' and cannot be named "
          "from here.")

    @staticmethod
    def deleteOrphaned(*__, **_) -> Never:
      """
      Qt's 'void
      QObjectPrivate::ConnectionData::deleteOrphaned(TaggedSignalVector o)':
      leans on 'QObjectPrivate::Connection::~Connection()', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
      """
      raise NotImplementedError(
          "'QObjectPrivate.ConnectionData.deleteOrphaned' has no cute "
          "function yet. Qt's 'void "
          "QObjectPrivate::ConnectionData::deleteOrphaned(TaggedSignalVector"
          " o)': leans on 'QObjectPrivate::Connection::~Connection()', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

    @staticmethod
    def removeConnection(*__, **_) -> Never:
      """
      Qt's 'void QObjectPrivate::ConnectionData::removeConnection(Connection
      *c)': leans on 'QThreadData::clearCurrentThreadData()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QObjectPrivate.ConnectionData.removeConnection' has no cute "
          "function yet. Qt's 'void "
          "QObjectPrivate::ConnectionData::removeConnection(Connection "
          "*c)': leans on 'QThreadData::clearCurrentThreadData()', which "
          "Qt's source does not mark for use from outside Qt and has no "
          "code for that could be taken.")

  class ConnectionList(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::ConnectionList: a plain Python
    object standing in front of one C++ QObjectPrivate::ConnectionList.

    C++ hands a QObjectPrivate::ConnectionList around as a copy, so every C++
    QObjectPrivate::ConnectionList behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QObjectPrivate::ConnectionList yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QObjectPrivate::ConnectionList::~ConnectionList()': the
      destructor: Python removes its C++ QObjectPrivate::ConnectionList by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QObjectPrivate::ConnectionList is created at the first use, not
      by 'QObjectPrivate::ConnectionList(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::ConnectionList back gives a copy
      the ritual made for Python, in a new cute
      QObjectPrivate::ConnectionList.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::ConnectionList'

    #  Qt's '~QObjectPrivate::ConnectionList()'. Naming it makes this a value
    #  class: Python owns every C++ QObjectPrivate::ConnectionList behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QObjectPrivate14ConnectionListD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ConnectionList:
      """
      Gives a new QObjectPrivate::ConnectionList made by Qt's copy
      constructor: a C++ QObjectPrivate::ConnectionList of its own, which
      Python owns, holding what this one holds.
      """
      return QObjectPrivate.ConnectionList(self)

    def __deepcopy__(self, memo: dict) -> ConnectionList:
      """As '__copy__': C++ copies a QObjectPrivate::ConnectionList whole."""
      return QObjectPrivate.ConnectionList(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ConnectionList::ConnectionList()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectionlist.html
      """
      #  QObjectPrivate::ConnectionList::ConnectionList()
      self._noteCreation(
          QObjectPrivate.ConnectionList, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate14ConnectionListC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.ConnectionList) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ConnectionList::ConnectionList(const
      QObjectPrivate::ConnectionList &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectionlist.html

      Parameters
      ----------

      other : QObjectPrivate.ConnectionList
        Passed on as a value: Qt reads the C++
        QObjectPrivate::ConnectionList, which stays Python's own.
      """
      #  QObjectPrivate::ConnectionList::ConnectionList(const
      #      QObjectPrivate::ConnectionList &other)
      self._noteCreation(
          QObjectPrivate.ConnectionList, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate14ConnectionListC1ERKS0_',
              self._valueOf(other),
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

  class ConnectionOrSignalVector(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::ConnectionOrSignalVector: a plain
    Python object standing in front of one C++
    QObjectPrivate::ConnectionOrSignalVector.

    C++ hands a QObjectPrivate::ConnectionOrSignalVector around as a copy, so
    every C++ QObjectPrivate::ConnectionOrSignalVector behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QObjectPrivate::ConnectionOrSignalVector yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QObjectPrivate::ConnectionOrSignalVector::~ConnectionOrSignalVector(
      )': the destructor: Python removes its C++
      QObjectPrivate::ConnectionOrSignalVector by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QObjectPrivate::ConnectionOrSignalVector is created at the
      first use, not by 'QObjectPrivate::ConnectionOrSignalVector(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::ConnectionOrSignalVector back gives
      a copy the ritual made for Python, in a new cute
      QObjectPrivate::ConnectionOrSignalVector.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::ConnectionOrSignalVector'

    #  Qt's '~QObjectPrivate::ConnectionOrSignalVector()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QObjectPrivate::ConnectionOrSignalVector behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ConnectionOrSignalVector:
      """
      Gives a new QObjectPrivate::ConnectionOrSignalVector made by Qt's copy
      constructor: a C++ QObjectPrivate::ConnectionOrSignalVector of its own,
      which Python owns, holding what this one holds.
      """
      return QObjectPrivate.ConnectionOrSignalVector(self)

    def __deepcopy__(self, memo: dict) -> ConnectionOrSignalVector:
      """As '__copy__': C++ copies a QObjectPrivate::ConnectionOrSignalVector whole."""
      return QObjectPrivate.ConnectionOrSignalVector(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ConnectionOrSignalVector::ConnectionOrSignalVector()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectionorsignalvector.html
      """
      #  QObjectPrivate::ConnectionOrSignalVector::ConnectionOrSignalVector()
      self._noteCreation(
          QObjectPrivate.ConnectionOrSignalVector, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QObjectPrivate.ConnectionOrSignalVector,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ConnectionOrSignalVector::ConnectionOrSignalVector(
      const QObjectPrivate::ConnectionOrSignalVector &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-connectionorsignalvector.html

      Parameters
      ----------

      other : QObjectPrivate.ConnectionOrSignalVector
        Passed on as a value: Qt reads the C++
        QObjectPrivate::ConnectionOrSignalVector, which stays Python's own.
      """
      #  QObjectPrivate::ConnectionOrSignalVector::
      #      ConnectionOrSignalVector(const
      #      QObjectPrivate::ConnectionOrSignalVector &other)
      self._noteCreation(
          QObjectPrivate.ConnectionOrSignalVector, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN14QObjectPrivate24ConnectionOrSignalVectorC1ERKS0_',
              self._valueOf(other),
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

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::ExtraData: a plain Python object
    standing in front of one C++ QObjectPrivate::ExtraData.

    C++ hands a QObjectPrivate::ExtraData around as a copy, so every C++
    QObjectPrivate::ExtraData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QObjectPrivate::ExtraData that has a ritual and
    that Python can call so far, 3 names in all: 'setObjectNameForwarder',
    'nameChangedForwarder', '_qt_property_objectName_offset'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QObjectPrivate::ExtraData that Python can read are attributes, 3 in all:
    'propertyNames', 'propertyValues', 'parent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QObjectPrivate::ExtraData::~ExtraData()': the destructor: Python
      removes its C++ QObjectPrivate::ExtraData by it, and has no other use
      for it.
    - Qt's 'reads the data member QList<Qt::TimerId>
      QObjectPrivate::ExtraData::runningTimers': a list of the enum
      'Qt::TimerId', which no class declares, so no class has the rituals of
      its list.

    What to expect
    --------------

    - The C++ QObjectPrivate::ExtraData is created at the first use, not by
      'QObjectPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::ExtraData back gives a copy the
      ritual made for Python, in a new cute QObjectPrivate::ExtraData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QObjectPrivate = WAIT['QObjectPrivate']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def _qt_property_objectName_offset() -> int:
      """
      Calls Qt's 'size_t
      QObjectPrivate::ExtraData::_qt_property_objectName_offset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-extradata.html
      """
      #  size_t QObjectPrivate::ExtraData::_qt_property_objectName_offset()
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN14QObjectPrivate9ExtraData30_qt_property_objectName_off'
          'setEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::ExtraData'

    #  What C++ makes a QObjectPrivate::ExtraData of, unasked, where a
    #  QObjectPrivate::ExtraData is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QObjectPrivate::ExtraData is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QObjectPrivate',)

    #  Qt's '~QObjectPrivate::ExtraData()'. Naming it makes this a value
    #  class: Python owns every C++ QObjectPrivate::ExtraData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QObjectPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::ExtraData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    propertyNames = Field()
    propertyValues = Field()
    parent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyNames.GET
    def _getPropertyNames(self) -> QList[QByteArray]:
      """
      Reads Qt's data member 'QList<QByteArray>
      QObjectPrivate::ExtraData::propertyNames' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QObjectPrivate::ExtraData. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QByteArray>
      #      QObjectPrivate::ExtraData::propertyNames
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate9ExtraData13propertyNames',
      )
      from . import QByteArray
      return QList[QByteArray]._cuteInside(address, self)

    @propertyValues.GET
    def _getPropertyValues(self) -> QList[QVariant]:
      """
      Reads Qt's data member 'QList<QVariant>
      QObjectPrivate::ExtraData::propertyValues' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QObjectPrivate::ExtraData. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVariant>
      #      QObjectPrivate::ExtraData::propertyValues
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate9ExtraData14propertyValues',
      )
      from . import QVariant
      return QList[QVariant]._cuteInside(address, self)

    @parent.GET
    def _getParent(self) -> Optional[QObjectPrivate]:
      """
      Reads Qt's data member 'QObjectPrivate *
      QObjectPrivate::ExtraData::parent'.
      """
      #  reads the data member QObjectPrivate *
      #      QObjectPrivate::ExtraData::parent
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate9ExtraData6parent',
      )
      return QObjectPrivate._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyNames.SET
    def _setPropertyNames(self, value: QList[QByteArray]) -> None:
      """
      Writes Qt's data member 'QList<QByteArray>
      QObjectPrivate::ExtraData::propertyNames'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if isinstance(value, (list, tuple)):
        value = QList[QByteArray](value)
      if not isinstance(value, QList[QByteArray]):
        raise TypeException('propertyNames', value, QList[QByteArray])
      #  writes the data member QList<QByteArray>
      #      QObjectPrivate::ExtraData::propertyNames
      self.uglySide.call(
          'ritual_set_14QObjectPrivate9ExtraData13propertyNames',
          self._valueOf(value),
      )

    @propertyValues.SET
    def _setPropertyValues(self, value: QList[QVariant]) -> None:
      """
      Writes Qt's data member 'QList<QVariant>
      QObjectPrivate::ExtraData::propertyValues'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QVariant
      if isinstance(value, (list, tuple)):
        value = QList[QVariant](value)
      if not isinstance(value, QList[QVariant]):
        raise TypeException('propertyValues', value, QList[QVariant])
      #  writes the data member QList<QVariant>
      #      QObjectPrivate::ExtraData::propertyValues
      self.uglySide.call(
          'ritual_set_14QObjectPrivate9ExtraData14propertyValues',
          self._valueOf(value),
      )

    @parent.SET
    def _setParent(self, value: QObjectPrivate) -> None:
      """
      Writes Qt's data member 'QObjectPrivate *
      QObjectPrivate::ExtraData::parent'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, (QObjectPrivate, NoneType)):
        raise TypeException('parent', value, QObjectPrivate, NoneType)
      #  writes the data member QObjectPrivate *
      #      QObjectPrivate::ExtraData::parent
      self.uglySide.call(
          'ritual_set_14QObjectPrivate9ExtraData6parent',
          self._addressOf(value, 'QObjectPrivate'),
      )

    @overload(str)
    def setObjectNameForwarder(self, name: str) -> None:
      """
      Calls Qt's 'void
      QObjectPrivate::ExtraData::setObjectNameForwarder(const QString
      &name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-extradata.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QObjectPrivate::ExtraData::setObjectNameForwarder(const QString
      #      &name)
      self.uglySide.call(
          'ritual_ZN14QObjectPrivate9ExtraData22setObjectNameForwarderERK7Q'
          'String',
          name,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QObjectPrivate::ExtraData made by Qt's copy constructor: a
      C++ QObjectPrivate::ExtraData of its own, which Python owns, holding
      what this one holds.
      """
      return QObjectPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QObjectPrivate::ExtraData whole."""
      return QObjectPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QObjectPrivate)
    @overload(NoneType)
    def __init__(self, ptr: Optional[QObjectPrivate]) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ExtraData::ExtraData(QObjectPrivate *ptr)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-extradata.html#ExtraData

      Parameters
      ----------

      ptr : Optional[QObjectPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QObjectPrivate::ExtraData::ExtraData(QObjectPrivate *ptr)
      self._noteCreation(QObjectPrivate.ExtraData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QObjectPrivate9ExtraDataC1EPS_',
          self._addressOf(ptr, 'QObjectPrivate'),
      ))

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::ExtraData::ExtraData(const QObjectPrivate::ExtraData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QObjectPrivate.ExtraData
        Passed on as a value: Qt reads the C++ QObjectPrivate::ExtraData,
        which stays Python's own.
      """
      #  QObjectPrivate::ExtraData::ExtraData(const QObjectPrivate::ExtraData
      #      &other)
      self._noteCreation(QObjectPrivate.ExtraData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QObjectPrivate9ExtraDataC1ERKS0_',
          self._valueOf(other),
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

    @overload(str)
    def nameChangedForwarder(self, name: str) -> None:
      """
      Calls Qt's 'void QObjectPrivate::ExtraData::nameChangedForwarder(const
      QString &name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-extradata.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QObjectPrivate::ExtraData::nameChangedForwarder(const QString
      #      &name)
      self.uglySide.call(
          'ritual_ZN14QObjectPrivate9ExtraData20nameChangedForwarderERK7QSt'
          'ring',
          name,
      )

  class Sender(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::Sender: a plain Python object
    standing in front of one C++ QObjectPrivate::Sender.

    C++ hands a QObjectPrivate::Sender around as a copy, so every C++
    QObjectPrivate::Sender behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QObjectPrivate::Sender that has a ritual and that
    Python can call so far, 1 name in all: 'receiverDeleted'. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QObjectPrivate::Sender that Python can read are attributes, 4 in all:
    'previous', 'receiver', 'sender', 'signal'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QObjectPrivate::Sender::Sender(QObject *receiver, QObject
      *sender, int signal, ConnectionData *receiverConnections)': names
      'QObjectPrivate::ConnectionData', which stands beside this class inside
      'QObjectPrivate' and cannot be named from here.
    - Qt's 'QObjectPrivate::Sender::~Sender()': the destructor: Python
      removes its C++ QObjectPrivate::Sender by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QObjectPrivate::Sender is created at the first use, not by
      'QObjectPrivate::Sender(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::Sender back gives a copy the ritual
      made for Python, in a new cute QObjectPrivate::Sender.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::Sender'

    #  Qt's '~QObjectPrivate::Sender()'. Naming it makes this a value class:
    #  Python owns every C++ QObjectPrivate::Sender behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QObjectPrivate6SenderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::Sender, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    previous = Field()
    receiver = Field()
    sender = Field()
    signal = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @previous.GET
    def _getPrevious(self) -> Optional[QObjectPrivate.Sender]:
      """
      Reads Qt's data member 'QObjectPrivate::Sender *
      QObjectPrivate::Sender::previous'.
      """
      #  reads the data member Sender * QObjectPrivate::Sender::previous
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate6Sender8previous',
      )
      return QObjectPrivate.Sender._cuteAt(address)

    @receiver.GET
    def _getReceiver(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject * QObjectPrivate::Sender::receiver'.
      """
      #  reads the data member QObject * QObjectPrivate::Sender::receiver
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate6Sender8receiver',
      )
      from . import QObject
      return QObject._cuteAt(address)

    @sender.GET
    def _getSender(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject * QObjectPrivate::Sender::sender'.
      """
      #  reads the data member QObject * QObjectPrivate::Sender::sender
      address = self.uglySide.call(
          'ritual_get_14QObjectPrivate6Sender6sender',
      )
      from . import QObject
      return QObject._cuteAt(address)

    @signal.GET
    def _getSignal(self) -> int:
      """
      Reads Qt's data member 'int QObjectPrivate::Sender::signal'.
      """
      #  reads the data member int QObjectPrivate::Sender::signal
      return self.uglySide.call('ritual_get_14QObjectPrivate6Sender6signal')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @previous.SET
    def _setPrevious(self, value: QObjectPrivate.Sender) -> None:
      """
      Writes Qt's data member 'QObjectPrivate::Sender *
      QObjectPrivate::Sender::previous'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, (QObjectPrivate.Sender, NoneType)):
        raise TypeException(
            'previous', value, QObjectPrivate.Sender, NoneType)
      #  writes the data member Sender * QObjectPrivate::Sender::previous
      self.uglySide.call(
          'ritual_set_14QObjectPrivate6Sender8previous',
          self._addressOf(value),
      )

    @receiver.SET
    def _setReceiver(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject * QObjectPrivate::Sender::receiver'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('receiver', value, QObject, NoneType)
      #  writes the data member QObject * QObjectPrivate::Sender::receiver
      self.uglySide.call(
          'ritual_set_14QObjectPrivate6Sender8receiver',
          self._addressOf(value, 'QObject'),
      )

    @sender.SET
    def _setSender(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject * QObjectPrivate::Sender::sender'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('sender', value, QObject, NoneType)
      #  writes the data member QObject * QObjectPrivate::Sender::sender
      self.uglySide.call(
          'ritual_set_14QObjectPrivate6Sender6sender',
          self._addressOf(value, 'QObject'),
      )

    @signal.SET
    def _setSignal(self, value: int) -> None:
      """
      Writes Qt's data member 'int QObjectPrivate::Sender::signal'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('signal', value, int)
      #  writes the data member int QObjectPrivate::Sender::signal
      self.uglySide.call('ritual_set_14QObjectPrivate6Sender6signal', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Sender:
      """
      Gives a new QObjectPrivate::Sender made by Qt's copy constructor: a C++
      QObjectPrivate::Sender of its own, which Python owns, holding what this
      one holds.
      """
      return QObjectPrivate.Sender(self)

    def __deepcopy__(self, memo: dict) -> Sender:
      """As '__copy__': C++ copies a QObjectPrivate::Sender whole."""
      return QObjectPrivate.Sender(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.Sender) -> None:
      """
      Notes what was given, for Qt's 'QObjectPrivate::Sender::Sender(const
      QObjectPrivate::Sender &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-sender.html#Sender

      Parameters
      ----------

      other : QObjectPrivate.Sender
        Passed on as a value: Qt reads the C++ QObjectPrivate::Sender, which
        stays Python's own.
      """
      #  QObjectPrivate::Sender::Sender(const QObjectPrivate::Sender &other)
      self._noteCreation(QObjectPrivate.Sender, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QObjectPrivate6SenderC1ERKS0_',
          self._valueOf(other),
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

    def receiverDeleted(self) -> None:
      """
      Calls Qt's 'void QObjectPrivate::Sender::receiverDeleted()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-sender.html#receiverDeleted
      """
      #  void QObjectPrivate::Sender::receiverDeleted()
      self.uglySide.call(
          'ritual_ZN14QObjectPrivate6Sender15receiverDeletedEv',
      )

  class SignalVector(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::SignalVector: a plain Python object
    standing in front of one C++ QObjectPrivate::SignalVector.

    C++ hands a QObjectPrivate::SignalVector around as a copy, so every C++
    QObjectPrivate::SignalVector behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QObjectPrivate::SignalVector that has a ritual and
    that Python can call so far, 1 name in all: 'count'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QObjectPrivate::SignalVector that Python can read are attributes, 1 in
    all: 'allocated'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ConnectionList &QObjectPrivate::SignalVector::at(int i)': gives
      'QObjectPrivate::ConnectionList', which stands beside this class inside
      'QObjectPrivate' and cannot be named from here.
    - Qt's 'const ConnectionList &QObjectPrivate::SignalVector::at(int i)
      const': gives 'QObjectPrivate::ConnectionList', which stands beside
      this class inside 'QObjectPrivate' and cannot be named from here.
    - Qt's 'QObjectPrivate::SignalVector::~SignalVector()': the destructor:
      Python removes its C++ QObjectPrivate::SignalVector by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QObjectPrivate::SignalVector is created at the first use, not
      by 'QObjectPrivate::SignalVector(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::SignalVector back gives a copy the
      ritual made for Python, in a new cute QObjectPrivate::SignalVector.
    - Each name of Qt's QObjectPrivate::SignalVector that has no cute
      function yet, 'at', holds a function that raises 'NotImplementedError',
      and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::SignalVector'

    #  Qt's '~QObjectPrivate::SignalVector()'. Naming it makes this a value
    #  class: Python owns every C++ QObjectPrivate::SignalVector behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QObjectPrivate12SignalVectorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::SignalVector, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    allocated = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allocated.GET
    def _getAllocated(self) -> int:
      """
      Reads Qt's data member 'quintptr
      QObjectPrivate::SignalVector::allocated'.
      """
      #  reads the data member quintptr
      #      QObjectPrivate::SignalVector::allocated
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate12SignalVector9allocated',
      )

    def count(self) -> int:
      """
      Calls Qt's 'int QObjectPrivate::SignalVector::count() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-signalvector.html#count
      """
      #  int QObjectPrivate::SignalVector::count() const
      return self.uglySide.call(
          'ritual_ZNK14QObjectPrivate12SignalVector5countEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allocated.SET
    def _setAllocated(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr
      QObjectPrivate::SignalVector::allocated'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('allocated', value, int)
      #  writes the data member quintptr
      #      QObjectPrivate::SignalVector::allocated
      self.uglySide.call(
          'ritual_set_14QObjectPrivate12SignalVector9allocated', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SignalVector:
      """
      Gives a new QObjectPrivate::SignalVector made by Qt's copy constructor:
      a C++ QObjectPrivate::SignalVector of its own, which Python owns,
      holding what this one holds.
      """
      return QObjectPrivate.SignalVector(self)

    def __deepcopy__(self, memo: dict) -> SignalVector:
      """As '__copy__': C++ copies a QObjectPrivate::SignalVector whole."""
      return QObjectPrivate.SignalVector(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::SignalVector::SignalVector()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-signalvector.html#SignalVector
      """
      #  QObjectPrivate::SignalVector::SignalVector()
      self._noteCreation(
          QObjectPrivate.SignalVector, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate12SignalVectorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.SignalVector) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::SignalVector::SignalVector(const
      QObjectPrivate::SignalVector &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-signalvector.html#SignalVector

      Parameters
      ----------

      other : QObjectPrivate.SignalVector
        Passed on as a value: Qt reads the C++ QObjectPrivate::SignalVector,
        which stays Python's own.
      """
      #  QObjectPrivate::SignalVector::SignalVector(const
      #      QObjectPrivate::SignalVector &other)
      self._noteCreation(
          QObjectPrivate.SignalVector, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate12SignalVectorC1ERKS0_',
              self._valueOf(other),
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

    @staticmethod
    def at(*__, **_) -> Never:
      """
      - Qt's 'ConnectionList &QObjectPrivate::SignalVector::at(int i)': gives
        'QObjectPrivate::ConnectionList', which stands beside this class
        inside 'QObjectPrivate' and cannot be named from here.
      - Qt's 'const ConnectionList &QObjectPrivate::SignalVector::at(int i)
        const': gives 'QObjectPrivate::ConnectionList', which stands beside
        this class inside 'QObjectPrivate' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QObjectPrivate.SignalVector.at' has no cute function yet. Qt's "
          "'ConnectionList &QObjectPrivate::SignalVector::at(int i)': gives "
          "'QObjectPrivate::ConnectionList', which stands beside this class "
          "inside 'QObjectPrivate' and cannot be named from here. Qt's "
          "'const ConnectionList &QObjectPrivate::SignalVector::at(int i) "
          "const': gives 'QObjectPrivate::ConnectionList', which stands "
          "beside this class inside 'QObjectPrivate' and cannot be named "
          "from here.")

  class TaggedSignalVector(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QObjectPrivate::TaggedSignalVector: a plain Python
    object standing in front of one C++ QObjectPrivate::TaggedSignalVector.

    C++ hands a QObjectPrivate::TaggedSignalVector around as a copy, so every
    C++ QObjectPrivate::TaggedSignalVector behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QObjectPrivate::TaggedSignalVector yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QObjectPrivate::TaggedSignalVector that Python can read are attributes, 1
    in all: 'c'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QObjectPrivate::TaggedSignalVector::TaggedSignalVector(std::nullptr_t
      a0)': takes in Python what
      'QObjectPrivate::TaggedSignalVector::TaggedSignalVector()' takes.
    - Qt's 'QObjectPrivate::TaggedSignalVector::TaggedSignalVector(Connection
      *v)': names 'QObjectPrivate::Connection', which stands beside this
      class inside 'QObjectPrivate' and cannot be named from here.
    - Qt's
      'QObjectPrivate::TaggedSignalVector::TaggedSignalVector(SignalVector
      *v)': names 'QObjectPrivate::SignalVector', which stands beside this
      class inside 'QObjectPrivate' and cannot be named from here.
    - Qt's 'SignalVector *QObjectPrivate::TaggedSignalVector::operator
      QObjectPrivate::SignalVector *() const': an operator Python has no name
      for.
    - Qt's 'Connection *QObjectPrivate::TaggedSignalVector::operator
      QObjectPrivate::Connection *() const': an operator Python has no name
      for.
    - Qt's 'uintptr_t QObjectPrivate::TaggedSignalVector::operator unsigned
      long() const': an operator Python has no name for.
    - Qt's 'QObjectPrivate::TaggedSignalVector::~TaggedSignalVector()': the
      destructor: Python removes its C++ QObjectPrivate::TaggedSignalVector
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QObjectPrivate::TaggedSignalVector is created at the first use,
      not by 'QObjectPrivate::TaggedSignalVector(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QObjectPrivate::TaggedSignalVector back gives a
      copy the ritual made for Python, in a new cute
      QObjectPrivate::TaggedSignalVector.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QObjectPrivate::TaggedSignalVector'

    #  Qt's '~QObjectPrivate::TaggedSignalVector()'. Naming it makes this a
    #  value class: Python owns every C++ QObjectPrivate::TaggedSignalVector
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QObjectPrivate18TaggedSignalVectorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QObjectPrivate::TaggedSignalVector, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    c = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @c.GET
    def _getC(self) -> int:
      """
      Reads Qt's data member 'quintptr
      QObjectPrivate::TaggedSignalVector::c'.
      """
      #  reads the data member quintptr QObjectPrivate::TaggedSignalVector::c
      return self.uglySide.call(
          'ritual_get_14QObjectPrivate18TaggedSignalVector1c',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @c.SET
    def _setC(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr
      QObjectPrivate::TaggedSignalVector::c'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('c', value, int)
      #  writes the data member quintptr
      #      QObjectPrivate::TaggedSignalVector::c
      self.uglySide.call(
          'ritual_set_14QObjectPrivate18TaggedSignalVector1c', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TaggedSignalVector:
      """
      Gives a new QObjectPrivate::TaggedSignalVector made by Qt's copy
      constructor: a C++ QObjectPrivate::TaggedSignalVector of its own, which
      Python owns, holding what this one holds.
      """
      return QObjectPrivate.TaggedSignalVector(self)

    def __deepcopy__(self, memo: dict) -> TaggedSignalVector:
      """As '__copy__': C++ copies a QObjectPrivate::TaggedSignalVector whole."""
      return QObjectPrivate.TaggedSignalVector(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::TaggedSignalVector::TaggedSignalVector()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-taggedsignalvector.html
      """
      #  QObjectPrivate::TaggedSignalVector::TaggedSignalVector()
      self._noteCreation(
          QObjectPrivate.TaggedSignalVector, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN14QObjectPrivate18TaggedSignalVectorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QObjectPrivate.TaggedSignalVector) -> None:
      """
      Notes what was given, for Qt's
      'QObjectPrivate::TaggedSignalVector::TaggedSignalVector(const
      QObjectPrivate::TaggedSignalVector &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qobjectprivate-taggedsignalvector.html

      Parameters
      ----------

      other : QObjectPrivate.TaggedSignalVector
        Passed on as a value: Qt reads the C++
        QObjectPrivate::TaggedSignalVector, which stays Python's own.
      """
      #  QObjectPrivate::TaggedSignalVector::TaggedSignalVector(const
      #      QObjectPrivate::TaggedSignalVector &other)
      self._noteCreation(
          QObjectPrivate.TaggedSignalVector, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN14QObjectPrivate18TaggedSignalVectorC1ERKS0_',
              self._valueOf(other),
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

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def get(o: Optional[QObject]) -> Optional[QObjectPrivate]:
    """
    Calls Qt's 'QObjectPrivate *QObjectPrivate::get(QObject *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#get

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObjectPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObjectPrivate *QObjectPrivate::get(QObject *o)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QObjectPrivate3getEP7QObject',
        CuteMixin._addressOf(o, 'QObject'),
    )
    return QObjectPrivate._cuteAt(address)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def deleteInOwnThread(object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObjectPrivate::deleteInOwnThread(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#deleteInOwnThread

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectPrivate::deleteInOwnThread(QObject *object)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN14QObjectPrivate17deleteInOwnThreadEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(
      QObject, int, QObject, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, QMetaObject,
  )
  @overload(
      QObject, int, QObject, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, NoneType,
  )
  @overload(
      QObject, int, QObject, object, NoneType, int, object, QMetaObject,
  )
  @overload(QObject, int, QObject, object, NoneType, int, object, NoneType)
  @overload(
      QObject, int, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, QMetaObject,
  )
  @overload(
      QObject, int, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, NoneType,
  )
  @overload(
      QObject, int, NoneType, object, NoneType, int, object, QMetaObject,
  )
  @overload(QObject, int, NoneType, object, NoneType, int, object, NoneType)
  @overload(
      NoneType, int, QObject, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, QMetaObject,
  )
  @overload(
      NoneType, int, QObject, object, WAIT['QtPrivate.QSlotObjectBase'], int,
      object, NoneType,
  )
  @overload(
      NoneType, int, QObject, object, NoneType, int, object, QMetaObject,
  )
  @overload(NoneType, int, QObject, object, NoneType, int, object, NoneType)
  @overload(
      NoneType, int, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      int, object, QMetaObject,
  )
  @overload(
      NoneType, int, NoneType, object, WAIT['QtPrivate.QSlotObjectBase'],
      int, object, NoneType,
  )
  @overload(
      NoneType, int, NoneType, object, NoneType, int, object, QMetaObject,
  )
  @overload(NoneType, int, NoneType, object, NoneType, int, object, NoneType)
  def connectImpl(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      slot: object,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: int,
      types: object,
      senderMetaObject: Optional[QMetaObject],
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObjectPrivate::connectImpl(const
    QObject *sender, int signal_index, const QObject *receiver, void **slot,
    QtPrivate::QSlotObjectBase *slotObj, int type, const int *types, const
    QMetaObject *senderMetaObject)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#connectImpl

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : int
      Passed on as it is.

    types : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    senderMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObjectPrivate::connectImpl(const QObject
    #      *sender, int signal_index, const QObject *receiver, void **slot,
    #      QtPrivate::QSlotObjectBase *slotObj, int type, const int *types,
    #      const QMetaObject *senderMetaObject)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    types = CuteMixin._memoryOf(types, ctypes.c_int, False)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QObjectPrivate11connectImplEPK7QObjectiS2_PPvPN9QtPriva'
        'te15QSlotObjectBaseEiPKiPK11QMetaObject',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'), slot[0],
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'), type,
        types[0], CuteMixin._addressOf(senderMetaObject, 'QMetaObject'),
    )
    return QMetaObject.Connection._cuteOwning(address)

  @staticmethod
  @overload(
      QObject, int, WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(QObject, int, NoneType, Qt.ConnectionType)
  @overload(
      NoneType, int, WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(NoneType, int, NoneType, Qt.ConnectionType)
  def connect(
      sender: Optional[QObject],
      signal_index: int,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObjectPrivate::connect(const QObject
    *sender, int signal_index, QtPrivate::QSlotObjectBase *slotObj,
    Qt::ConnectionType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObjectPrivate::connect(const QObject *sender,
    #      int signal_index, QtPrivate::QSlotObjectBase *slotObj,
    #      Qt::ConnectionType type)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QObjectPrivate7connectEPK7QObjectiPN9QtPrivate15QSlotOb'
        'jectBaseEN2Qt14ConnectionTypeE',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @staticmethod
  @overload(
      QObject, int, QObject, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(QObject, int, QObject, NoneType, Qt.ConnectionType)
  @overload(
      QObject, int, NoneType, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(QObject, int, NoneType, NoneType, Qt.ConnectionType)
  @overload(
      NoneType, int, QObject, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(NoneType, int, QObject, NoneType, Qt.ConnectionType)
  @overload(
      NoneType, int, NoneType, WAIT['QtPrivate.QSlotObjectBase'],
      Qt.ConnectionType,
  )
  @overload(NoneType, int, NoneType, NoneType, Qt.ConnectionType)
  def connect(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType,
  ) -> QMetaObject.Connection:
    """
    Calls Qt's 'QMetaObject::Connection QObjectPrivate::connect(const QObject
    *sender, int signal_index, const QObject *receiver,
    QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number.

    Returns
    -------

    QMetaObject.Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QObjectPrivate::connect(const QObject *sender,
    #      int signal_index, const QObject *receiver,
    #      QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QObjectPrivate7connectEPK7QObjectiS2_PN9QtPrivate15QSlo'
        'tObjectBaseEN2Qt14ConnectionTypeE',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  @staticmethod
  @overload(QObject, int, object)
  @overload(NoneType, int, object)
  def disconnect(
      sender: Optional[QObject],
      signal_index: int,
      slot: object,
  ) -> bool:
    """
    Calls Qt's 'bool QObjectPrivate::disconnect(const QObject *sender, int
    signal_index, void **slot)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#disconnect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QObjectPrivate::disconnect(const QObject *sender, int
    #      signal_index, void **slot)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QObjectPrivate10disconnectEPK7QObjectiPPv',
        CuteMixin._addressOf(sender, 'QObject'), signal_index, slot[0],
    )

  @staticmethod
  @overload(QObject, int, QObject, object)
  @overload(QObject, int, NoneType, object)
  @overload(NoneType, int, QObject, object)
  @overload(NoneType, int, NoneType, object)
  def disconnect(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      slot: object,
  ) -> bool:
    """
    Calls Qt's 'bool QObjectPrivate::disconnect(const QObject *sender, int
    signal_index, const QObject *receiver, void **slot)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#disconnect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QObjectPrivate::disconnect(const QObject *sender, int
    #      signal_index, const QObject *receiver, void **slot)
    slot = CuteMixin._memoryOf(slot, ctypes.c_void_p, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QObjectPrivate10disconnectEPK7QObjectiS2_PPv',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'), slot[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectPrivate'

  #  What C++ makes a QObjectPrivate of, unasked, where a QObjectPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QObjectPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtPrivate_6_12_0',)

  #  A C++ QObjectPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QObjectPrivate'

  #  The functions Qt calls itself that QObjectPrivate is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'flagsForDumping': (
          'std::string QObjectPrivate::flagsForDumping() const',
      ),
  }

  #  The functions Qt calls itself that QObjectPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'writeToDebugStream': (
          ('_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDebug'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QObjectPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  extraData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extraData.GET
  def _getExtraData(self) -> Optional[ExtraData]:
    """
    Reads Qt's data member 'QObjectPrivate::ExtraData *
    QObjectPrivate::extraData'.
    """
    #  reads the data member ExtraData * QObjectPrivate::extraData
    address = self._callAs(
        'QObjectPrivate', 'ritual_get_14QObjectPrivate9extraData',
    )
    return QObjectPrivate.ExtraData._cuteAt(address)

  @overload(str)
  @overload(NoneType)
  def receiverList(self, signal: Optional[str]) -> QList[QObject]:
    """
    Calls Qt's 'QObjectList QObjectPrivate::receiverList(const char *signal)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#receiverList

    Parameters
    ----------

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QObjectList QObjectPrivate::receiverList(const char *signal) const
    address = self._callAs(
        'QObjectPrivate', 'ritual_ZNK14QObjectPrivate12receiverListEPKc',
        self._bytesOf(signal),
    )
    from . import QObject
    return QList[QObject]._cuteOwning(address)

  @overload(str)
  @overload(NoneType)
  @overload(str, object)
  @overload(NoneType, object)
  def signalIndex(
      self,
      signalName: Optional[str],
      meta: object = None,
  ) -> int:
    """
    Calls Qt's 'int QObjectPrivate::signalIndex(const char *signalName, const
    QMetaObject **meta) const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#signalIndex

    Parameters
    ----------

    signalName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    meta : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.
    """
    #  int QObjectPrivate::signalIndex(const char *signalName, const
    #      QMetaObject **meta) const
    meta = self._memoryOf(meta, ctypes.c_void_p, True)
    return self._callAs(
        'QObjectPrivate',
        'ritual_ZNK14QObjectPrivate11signalIndexEPKcPPK11QMetaObject',
        self._bytesOf(signalName), meta[0],
    )

  @overload(int)
  @overload(int, bool)
  def isSignalConnected(
      self,
      signalIdx: int,
      checkDeclarative: bool = True,
  ) -> bool:
    """
    Calls Qt's 'bool QObjectPrivate::isSignalConnected(uint signalIdx, bool
    checkDeclarative) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#isSignalConnected

    Parameters
    ----------

    signalIdx : int
      Passed on as it is.

    checkDeclarative : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QObjectPrivate::isSignalConnected(uint signalIdx, bool
    #      checkDeclarative) const
    return self._callAs(
        'QObjectPrivate', 'ritual_ZNK14QObjectPrivate17isSignalConnectedEjb',
        signalIdx, checkDeclarative,
    )

  @overload(int)
  def maybeSignalConnected(self, signalIndex: int) -> bool:
    """
    Calls Qt's 'bool QObjectPrivate::maybeSignalConnected(uint signalIndex)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#maybeSignalConnected

    Parameters
    ----------

    signalIndex : int
      Passed on as it is.
    """
    #  bool QObjectPrivate::maybeSignalConnected(uint signalIndex) const
    return self._callAs(
        'QObjectPrivate',
        'ritual_ZNK14QObjectPrivate20maybeSignalConnectedEj',
        signalIndex,
    )

  @overload(int)
  def isDeclarativeSignalConnected(self, signalIdx: int) -> bool:
    """
    Calls Qt's 'bool QObjectPrivate::isDeclarativeSignalConnected(uint
    signalIdx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#isDeclarativeSignalConnected

    Parameters
    ----------

    signalIdx : int
      Passed on as it is.
    """
    #  bool QObjectPrivate::isDeclarativeSignalConnected(uint signalIdx)
    #      const
    return self._callAs(
        'QObjectPrivate',
        'ritual_ZNK14QObjectPrivate28isDeclarativeSignalConnectedEj',
        signalIdx,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extraData.SET
  def _setExtraData(self, value: ExtraData) -> None:
    """
    Writes Qt's data member 'QObjectPrivate::ExtraData *
    QObjectPrivate::extraData'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QObjectPrivate.ExtraData, NoneType)):
      raise TypeException(
          'extraData', value, QObjectPrivate.ExtraData, NoneType)
    #  writes the data member ExtraData * QObjectPrivate::extraData
    self._callAs(
        'QObjectPrivate', 'ritual_set_14QObjectPrivate9extraData',
        self._addressOf(value),
    )

  @overload(str)
  def setObjectNameWithoutBindings(self, name: str) -> None:
    """
    Calls Qt's 'void QObjectPrivate::setObjectNameWithoutBindings(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#setObjectNameWithoutBindings

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QObjectPrivate::setObjectNameWithoutBindings(const QString &name)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate28setObjectNameWithoutBindingsERK7QString',
        name,
    )

  @overload(QObject)
  @overload(NoneType)
  def setParent_helper(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QObjectPrivate::setParent_helper(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#setParent_helper

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectPrivate::setParent_helper(QObject *a0)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate16setParent_helperEP7QObject',
        self._addressOf(o, 'QObject'),
    )

  @overload(QThreadData, QThreadData, QBindingStatus)
  @overload(QThreadData, QThreadData, NoneType)
  @overload(QThreadData, NoneType, QBindingStatus)
  @overload(QThreadData, NoneType, NoneType)
  @overload(NoneType, QThreadData, QBindingStatus)
  @overload(NoneType, QThreadData, NoneType)
  @overload(NoneType, NoneType, QBindingStatus)
  @overload(NoneType, NoneType, NoneType)
  def setThreadData_helper(
      self,
      currentData: Optional[QThreadData],
      targetData: Optional[QThreadData],
      status: Optional[QBindingStatus],
  ) -> None:
    """
    Calls Qt's 'void QObjectPrivate::setThreadData_helper(QThreadData
    *currentData, QThreadData *targetData, QBindingStatus *status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#setThreadData_helper

    Parameters
    ----------

    currentData : Optional[QThreadData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    targetData : Optional[QThreadData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    status : Optional[QBindingStatus]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectPrivate::setThreadData_helper(QThreadData *currentData,
    #      QThreadData *targetData, QBindingStatus *status)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate20setThreadData_helperEP11QThreadDataS1_P'
        '14QBindingStatus',
        self._addressOf(currentData), self._addressOf(targetData),
        self._addressOf(status),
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

  @overload()
  @overload(QtPrivate_6_12_0)
  def __init__(
      self,
      version: QtPrivate_6_12_0 = QtPrivate_6_12_0.QObjectPrivateVersion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QObjectPrivate::QObjectPrivate(decltype(QObjectPrivateVersion)
    version)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#QObjectPrivate

    Parameters
    ----------

    version : QtPrivate_6_12_0
      Passed on as its number. May be left out, as in Qt: it is then
      QtPrivate_6_12_0.QObjectPrivateVersion.
    """
    #  QObjectPrivate::QObjectPrivate(decltype(QObjectPrivateVersion)
    #      version)
    self._noteCreation(QObjectPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QObjectPrivateC1E16QtPrivate_6_12_0',
        version.value,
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

  def q_func(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QObjectPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#q_func

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QObjectPrivate::q_func()
    address = self._callAs(
        'QObjectPrivate', 'ritual_ZN14QObjectPrivate6q_funcEv',
    )
    from . import QObject
    return QObject._cuteAt(address)

  def ensureExtraData(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::ensureExtraData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#ensureExtraData
    """
    #  void QObjectPrivate::ensureExtraData()
    self._callAs(
        'QObjectPrivate', 'ritual_ZN14QObjectPrivate15ensureExtraDataEv',
    )

  def deleteChildren(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::deleteChildren()'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#deleteChildren
    """
    #  void QObjectPrivate::deleteChildren()
    self._callAs(
        'QObjectPrivate', 'ritual_ZN14QObjectPrivate14deleteChildrenEv',
    )

  def clearBindingStorage(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::clearBindingStorage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#clearBindingStorage
    """
    #  void QObjectPrivate::clearBindingStorage()
    self._callAs(
        'QObjectPrivate', 'ritual_ZN14QObjectPrivate19clearBindingStorageEv',
    )

  def moveToThread_helper(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::moveToThread_helper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#moveToThread_helper
    """
    #  void QObjectPrivate::moveToThread_helper()
    self._callAs(
        'QObjectPrivate', 'ritual_ZN14QObjectPrivate19moveToThread_helperEv',
    )

  def ensureConnectionData(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::ensureConnectionData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#ensureConnectionData
    """
    #  void QObjectPrivate::ensureConnectionData()
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate20ensureConnectionDataEv',
    )

  @overload(int, Connection)
  @overload(int, NoneType)
  def addConnection(self, signal: int, c: Optional[Connection]) -> None:
    """
    Calls Qt's 'void QObjectPrivate::addConnection(int signal, Connection
    *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#addConnection

    Parameters
    ----------

    signal : int
      Passed on as it is.

    c : Optional[Connection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QObjectPrivate::addConnection(int signal, Connection *c)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate13addConnectionEiPNS_10ConnectionE',
        signal, self._addressOf(c),
    )

  @overload(QMetaMethod)
  def connectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QObjectPrivate::connectNotify(const QMetaMethod
    &signal)'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectprivate.html#connectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QObjectPrivate::connectNotify(const QMetaMethod &signal)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate13connectNotifyERK11QMetaMethod',
        self._valueOf(signal),
    )

  @overload(QMetaMethod)
  def disconnectNotify(self, signal: QMetaMethod) -> None:
    """
    Calls Qt's 'void QObjectPrivate::disconnectNotify(const QMetaMethod
    &signal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#disconnectNotify

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QObjectPrivate::disconnectNotify(const QMetaMethod &signal)
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate16disconnectNotifyERK11QMetaMethod',
        self._valueOf(signal),
    )

  def reinitBindingStorageAfterThreadMove(self) -> None:
    """
    Calls Qt's 'void QObjectPrivate::reinitBindingStorageAfterThreadMove()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html
    """
    #  void QObjectPrivate::reinitBindingStorageAfterThreadMove()
    self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate35reinitBindingStorageAfterThreadMoveEv',
    )

  @overload(QDebug)
  def writeToDebugStream(self, dbg: QDebug) -> None:
    """
    Calls Qt's 'void QObjectPrivate::writeToDebugStream(QDebug &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#writeToDebugStream

    Parameters
    ----------

    dbg : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
    ritual = 'ritual_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug'
    self._callAs('QObjectPrivate', ritual, self._addressOf(dbg))

  @overload(QMetaProperty)
  def getPropertyAdaptorSlotObject(
      self,
      property: QMetaProperty,
  ) -> Optional[QtPrivate.QPropertyAdaptorSlotObject]:
    """
    Calls Qt's 'QtPrivate::QPropertyAdaptorSlotObject
    *QObjectPrivate::getPropertyAdaptorSlotObject(const QMetaProperty
    &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qobjectprivate.html#getPropertyAdaptorSlotObject

    Parameters
    ----------

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.

    Returns
    -------

    Optional[QtPrivate.QPropertyAdaptorSlotObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QPropertyAdaptorSlotObject
    #      *QObjectPrivate::getPropertyAdaptorSlotObject(const QMetaProperty
    #      &property)
    address = self._callAs(
        'QObjectPrivate',
        'ritual_ZN14QObjectPrivate28getPropertyAdaptorSlotObjectERK13QMetaP'
        'roperty',
        self._valueOf(property),
    )
    return QtPrivate.QPropertyAdaptorSlotObject._cuteAt(address)

  @staticmethod
  def flagsForDumping(*__, **_) -> Never:
    """
    Qt's 'std::string QObjectPrivate::flagsForDumping() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QObjectPrivate.flagsForDumping' has no cute function yet. Qt's "
        "'std::string QObjectPrivate::flagsForDumping() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def removeConnection(*__, **_) -> Never:
    """
    Qt's 'bool QObjectPrivate::removeConnection(Connection *c)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'signalSlotLock'.
    """
    raise NotImplementedError(
        "'QObjectPrivate.removeConnection' has no cute function yet. Qt's "
        "'bool QObjectPrivate::removeConnection(Connection *c)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'signalSlotLock'.")
