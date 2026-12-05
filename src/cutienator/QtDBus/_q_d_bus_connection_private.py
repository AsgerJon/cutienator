"""
QDBusConnectionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusconnection_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusConnectionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QObject, QSet, QStringList
from . import QDBusConnection

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QEvent, QMetaObject, QMetaType
  from ..QtCore import QTimerEvent, QVariant
  from . import QDBusError, QDBusMessage, QDBusPendingCallPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDBusError = WAIT['QDBusError']
  QDBusMessage = WAIT['QDBusMessage']
  QDBusPendingCallPrivate = WAIT['QDBusPendingCallPrivate']
  QEvent = WAIT['QEvent']
  QMetaObject = WAIT['QMetaObject']
  QMetaType = WAIT['QMetaType']
  QTimerEvent = WAIT['QTimerEvent']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusConnectionPrivate(QObject):
  """
  The cute side of Qt's QDBusConnectionPrivate: a plain Python object
  standing in front of one C++ QDBusConnectionPrivate.

  It is built on the cute 'QObject', as Qt's QDBusConnectionPrivate is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusConnectionPrivate that has a ritual and that
  Python can call so far, 30 names in all: 'metaObject',
  'shouldWatchService', 'unregisterObject', 'registerService',
  'unregisterService', 'postEventToThread', 'checkThread',
  'collectAllObjects', 'isServiceRegisteredByThread', 'timerEvent',
  'setDispatchEnabled', 'doDispatch', 'socketRead', 'socketWrite',
  'objectDestroyed', 'relaySignal', 'serviceOwnerChangedNoLock',
  'registerServiceNoLock', 'unregisterServiceNoLock',
  'handleDBusDisconnection', 'dispatchStatusChanged', 'spyHooksFinished',
  'messageNeedsSending', 'serviceOwnerChanged', 'callWithCallbackFailed',
  'connectionCapabilities', 'findSlot', 'prepareHook', 'd', 'q'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QDBusConnectionPrivate that Python can
  read are attributes, 13 in all: 'ref', 'capabilities', 'name',
  'baseService', 'serverConnectionNames', 'mode', 'lastError',
  'serviceNames', 'matchRefCounts', 'rootNode',
  'anonymousAuthenticationAllowed', 'dispatchEnabled', 'isAuthenticated'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDBusConnectionPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QDBusConnectionPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'reads the data member PendingMessageList
    QDBusConnectionPrivate::pendingMessages': a list of 'QDBusMessage', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.
  - Qt's 'reads the data member MetaObjectHash
    QDBusConnectionPrivate::cachedMetaObjects': a map of 'QHash<QString,
    QDBusMetaObject *>', whose class has no rituals of that map, so its cute
    class makes no kind of map of it.
  - Qt's 'reads the data member PendingCallList
    QDBusConnectionPrivate::pendingCalls': a list of
    'QDBusPendingCallPrivate', whose class has no rituals of that list, so
    its cute class makes no kind of list of it.

  What has no ritual
  ------------------

  48 of the 80 functions Qt declares: 21 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 17 leans on
  'QDBusConnectionPrivate; 3 leans on 'qdbus_resolve_me(char const*)', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken; 3 leans on 'qDBusPropertyGetAll(QDBusConnectionPrivate; 2
  not a gap; 1 the compiler refuses its ritual as it would be written here; 1
  leans on 'QDBusAdaptorConnector.

  What to expect
  --------------

  - The C++ QDBusConnectionPrivate is created at the first use, not by
    'QDBusConnectionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusConnectionPrivate.
  - Qt tells when it has removed the C++ QDBusConnectionPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDBusConnectionPrivate that has no cute function yet,
    '__init__', 'activateCall', 'activateInternalFilters', 'activateObject',
    'activateSignal', 'addSignalHook', 'addSignalHookImpl',
    'closeConnection', 'connectRelay', 'connectSignal', 'createBusService',
    'deliverCall', 'disconnectRelay', 'disconnectSignal',
    'enableDispatchDelayed', 'findMetaObject', 'getNameOwner',
    'getNameOwnerNoCache', 'handleAuthentication', 'handleError',
    'handleMessage', 'handleObjectCall', 'handleSignal', 'prepareReply',
    'processFinishedCall', 'registerObject', 'removeSignalHook',
    'removeSignalHookImpl', 'removeSignalHookNoLock', 'send', 'sendError',
    'sendInternal', 'sendWithReply', 'sendWithReplyAsync',
    'sendWithReplyLocal', 'setConnection', 'setPeer', 'setServer',
    'unwatchService', 'watchForDBusDisconnection', 'watchService', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDBusConnectionPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ConnectionMode(CuteNum):
    """
    The enum 'QDBusConnectionPrivate::ConnectionMode' of Qt, with the 4 names
    Qt gives in it.
    """

    InvalidMode = Kee[int](0)
    ServerMode = Kee[int](1)
    ClientMode = Kee[int](2)
    PeerMode = Kee[int](3)

  class TreeNodeType(CuteNum):
    """
    The enum 'QDBusConnectionPrivate::TreeNodeType' of Qt, with the 2 names
    Qt gives in it.
    """

    Object = Kee[int](0)
    VirtualObject = Kee[int](16777216)

  #  The classes Qt writes inside QDBusConnectionPrivate, each a class in
  #  here as in C++.

  class ArgMatchRules(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusConnectionPrivate::ArgMatchRules: a plain
    Python object standing in front of one C++
    QDBusConnectionPrivate::ArgMatchRules.

    C++ hands a QDBusConnectionPrivate::ArgMatchRules around as a copy, so
    every C++ QDBusConnectionPrivate::ArgMatchRules behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDBusConnectionPrivate::ArgMatchRules that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusConnectionPrivate::ArgMatchRules that Python can read are
    attributes, 2 in all: 'args', 'arg0namespace'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusConnectionPrivate::ArgMatchRules::~ArgMatchRules()': the
      destructor: Python removes its C++
      QDBusConnectionPrivate::ArgMatchRules by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QDBusConnectionPrivate::ArgMatchRules is created at the first
      use, not by 'QDBusConnectionPrivate::ArgMatchRules(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusConnectionPrivate::ArgMatchRules back gives a
      copy the ritual made for Python, in a new cute
      QDBusConnectionPrivate::ArgMatchRules.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusConnectionPrivate::ArgMatchRules'

    #  Qt's '~QDBusConnectionPrivate::ArgMatchRules()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QDBusConnectionPrivate::ArgMatchRules behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusConnectionPrivate::ArgMatchRules, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    args = Field()
    arg0namespace = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @args.GET
    def _getArgs(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QDBusConnectionPrivate::ArgMatchRules::args' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QDBusConnectionPrivate::ArgMatchRules. It keeps this object alive while
      it is held.
      """
      #  reads the data member QStringList
      #      QDBusConnectionPrivate::ArgMatchRules::args
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate13ArgMatchRules4args',
      )
      return QStringList._cuteInside(address, self)

    @arg0namespace.GET
    def _getArg0namespace(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::ArgMatchRules::arg0namespace'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::ArgMatchRules::arg0namespace
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate13ArgMatchRules13arg0namespac'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @args.SET
    def _setArgs(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QDBusConnectionPrivate::ArgMatchRules::args'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('args', value, QStringList)
      #  writes the data member QStringList
      #      QDBusConnectionPrivate::ArgMatchRules::args
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate13ArgMatchRules4args',
          self._valueOf(value),
      )

    @arg0namespace.SET
    def _setArg0namespace(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::ArgMatchRules::arg0namespace'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('arg0namespace', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::ArgMatchRules::arg0namespace
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate13ArgMatchRules13arg0namespac'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ArgMatchRules:
      """
      Gives a new QDBusConnectionPrivate::ArgMatchRules made by Qt's copy
      constructor: a C++ QDBusConnectionPrivate::ArgMatchRules of its own,
      which Python owns, holding what this one holds.
      """
      return QDBusConnectionPrivate.ArgMatchRules(self)

    def __deepcopy__(self, memo: dict) -> ArgMatchRules:
      """As '__copy__': C++ copies a QDBusConnectionPrivate::ArgMatchRules whole."""
      return QDBusConnectionPrivate.ArgMatchRules(self)

    @overload(THIS)
    def __eq__(self, other: QDBusConnectionPrivate.ArgMatchRules) -> bool:
      """
      Calls Qt's 'bool
      QDBusConnectionPrivate::ArgMatchRules::operator==(const ArgMatchRules
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-argmatchrules.html

      Parameters
      ----------

      other : QDBusConnectionPrivate.ArgMatchRules
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::ArgMatchRules, which stays Python's own.
      """
      #  bool QDBusConnectionPrivate::ArgMatchRules::operator==(const
      #      ArgMatchRules &other) const
      return self.uglySide.call(
          'ritual_ZNK22QDBusConnectionPrivate13ArgMatchRuleseqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-argmatchrules.html
      """
      #  QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules()
      self._noteCreation(
          QDBusConnectionPrivate.ArgMatchRules, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusConnectionPrivate.ArgMatchRules) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules(const
      QDBusConnectionPrivate::ArgMatchRules &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-argmatchrules.html

      Parameters
      ----------

      other : QDBusConnectionPrivate.ArgMatchRules
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::ArgMatchRules, which stays Python's own.
      """
      #  QDBusConnectionPrivate::ArgMatchRules::ArgMatchRules(const
      #      QDBusConnectionPrivate::ArgMatchRules &other)
      self._noteCreation(
          QDBusConnectionPrivate.ArgMatchRules, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate13ArgMatchRulesC1ERKS0_',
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

  class ObjectTreeNode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusConnectionPrivate::ObjectTreeNode: a plain
    Python object standing in front of one C++
    QDBusConnectionPrivate::ObjectTreeNode.

    C++ hands a QDBusConnectionPrivate::ObjectTreeNode around as a copy, so
    every C++ QDBusConnectionPrivate::ObjectTreeNode behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDBusConnectionPrivate::ObjectTreeNode that has a
    ritual and that Python can call so far, 2 names in all: '__lt__',
    'isActive'. It can be made from Python, in 3 ways; see '__init__'. The
    data members of Qt's QDBusConnectionPrivate::ObjectTreeNode that Python
    can read are attributes, 3 in all: 'name', 'interfaceName', 'flags'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'bool
      QDBusConnectionPrivate::ObjectTreeNode::operator<(QStringView other)
      const': takes in Python what 'bool
      QDBusConnectionPrivate::ObjectTreeNode::operator<(const QString &other)
      const' takes.
    - Qt's 'QDBusConnectionPrivate::ObjectTreeNode::~ObjectTreeNode()': the
      destructor: Python removes its C++
      QDBusConnectionPrivate::ObjectTreeNode by it, and has no other use for
      it.
    - Qt's 'reads the data member DataList
      QDBusConnectionPrivate::ObjectTreeNode::children': a list of
      'QDBusConnectionPrivate::ObjectTreeNode', whose class has no rituals of
      that list, so its cute class makes no kind of list of it.

    What to expect
    --------------

    - The C++ QDBusConnectionPrivate::ObjectTreeNode is created at the first
      use, not by 'QDBusConnectionPrivate::ObjectTreeNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusConnectionPrivate::ObjectTreeNode back gives a
      copy the ritual made for Python, in a new cute
      QDBusConnectionPrivate::ObjectTreeNode.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusConnectionPrivate::ObjectTreeNode'

    #  What C++ makes a QDBusConnectionPrivate::ObjectTreeNode of, unasked,
    #  where a QDBusConnectionPrivate::ObjectTreeNode is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QDBusConnectionPrivate::ObjectTreeNode is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('str',)

    #  Qt's '~QDBusConnectionPrivate::ObjectTreeNode()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QDBusConnectionPrivate::ObjectTreeNode behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusConnectionPrivate::ObjectTreeNode, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    name = Field()
    interfaceName = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::ObjectTreeNode::name'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::ObjectTreeNode::name
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate14ObjectTreeNode4name',
      )

    @interfaceName.GET
    def _getInterfaceName(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::ObjectTreeNode::interfaceName'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::ObjectTreeNode::interfaceName
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate14ObjectTreeNode13interfaceNa'
          'me',
      )

    @flags.GET
    def _getFlags(self) -> QDBusConnection.RegisterOptions:
      """
      Reads Qt's data member 'QDBusConnection::RegisterOptions
      QDBusConnectionPrivate::ObjectTreeNode::flags'.
      """
      #  reads the data member QDBusConnection::RegisterOptions
      #      QDBusConnectionPrivate::ObjectTreeNode::flags
      return QDBusConnection.RegisterOptions(self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate14ObjectTreeNode5flags',
      ))

    def isActive(self) -> bool:
      """
      Calls Qt's 'bool QDBusConnectionPrivate::ObjectTreeNode::isActive()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-objecttreenode.html
      """
      #  bool QDBusConnectionPrivate::ObjectTreeNode::isActive() const
      return self.uglySide.call(
          'ritual_ZNK22QDBusConnectionPrivate14ObjectTreeNode8isActiveEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::ObjectTreeNode::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::ObjectTreeNode::name
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate14ObjectTreeNode4name', value,
      )

    @interfaceName.SET
    def _setInterfaceName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::ObjectTreeNode::interfaceName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('interfaceName', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::ObjectTreeNode::interfaceName
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate14ObjectTreeNode13interfaceNa'
          'me',
          value,
      )

    @flags.SET
    def _setFlags(self, value: QDBusConnection.RegisterOptions) -> None:
      """
      Writes Qt's data member 'QDBusConnection::RegisterOptions
      QDBusConnectionPrivate::ObjectTreeNode::flags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QDBusConnection.RegisterOptions):
        raise TypeException('flags', value, QDBusConnection.RegisterOptions)
      #  writes the data member QDBusConnection::RegisterOptions
      #      QDBusConnectionPrivate::ObjectTreeNode::flags
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate14ObjectTreeNode5flags',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectTreeNode:
      """
      Gives a new QDBusConnectionPrivate::ObjectTreeNode made by Qt's copy
      constructor: a C++ QDBusConnectionPrivate::ObjectTreeNode of its own,
      which Python owns, holding what this one holds.
      """
      return QDBusConnectionPrivate.ObjectTreeNode(self)

    def __deepcopy__(self, memo: dict) -> ObjectTreeNode:
      """As '__copy__': C++ copies a QDBusConnectionPrivate::ObjectTreeNode whole."""
      return QDBusConnectionPrivate.ObjectTreeNode(self)

    @overload(str)
    def __lt__(self, other: str) -> bool:
      """
      Calls Qt's 'bool
      QDBusConnectionPrivate::ObjectTreeNode::operator<(const QString &other)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-objecttreenode.html

      Parameters
      ----------

      other : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  bool QDBusConnectionPrivate::ObjectTreeNode::operator<(const QString
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK22QDBusConnectionPrivate14ObjectTreeNodeltERK7QString',
          other,
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-objecttreenode.html
      """
      #  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode()
      self._noteCreation(
          QDBusConnectionPrivate.ObjectTreeNode, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1Ev',
          ))

    @overload(str)
    def __init__(self, n: str) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const QString
      &n)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-objecttreenode.html

      Parameters
      ----------

      n : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const QString
      #      &n)
      self._noteCreation(
          QDBusConnectionPrivate.ObjectTreeNode, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1ERK7QStri'
              'ng',
              n,
          ))

    @overload(THIS)
    def __init__(self, other: QDBusConnectionPrivate.ObjectTreeNode) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const
      QDBusConnectionPrivate::ObjectTreeNode &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-objecttreenode.html

      Parameters
      ----------

      other : QDBusConnectionPrivate.ObjectTreeNode
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::ObjectTreeNode, which stays Python's own.
      """
      #  QDBusConnectionPrivate::ObjectTreeNode::ObjectTreeNode(const
      #      QDBusConnectionPrivate::ObjectTreeNode &other)
      self._noteCreation(
          QDBusConnectionPrivate.ObjectTreeNode, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate14ObjectTreeNodeC1ERKS0_',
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

  class SignalHook(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusConnectionPrivate::SignalHook: a plain Python
    object standing in front of one C++ QDBusConnectionPrivate::SignalHook.

    C++ hands a QDBusConnectionPrivate::SignalHook around as a copy, so every
    C++ QDBusConnectionPrivate::SignalHook behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QDBusConnectionPrivate::SignalHook yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusConnectionPrivate::SignalHook that Python can read are attributes, 7
    in all: 'service', 'path', 'signature', 'obj', 'midx', 'params',
    'matchRule'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusConnectionPrivate::SignalHook::~SignalHook()': the
      destructor: Python removes its C++ QDBusConnectionPrivate::SignalHook
      by it, and has no other use for it.
    - Qt's 'reads the data member ArgMatchRules
      QDBusConnectionPrivate::SignalHook::argumentMatch': names
      'QDBusConnectionPrivate::ArgMatchRules', which stands beside this class
      inside 'QDBusConnectionPrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QDBusConnectionPrivate::SignalHook is created at the first use,
      not by 'QDBusConnectionPrivate::SignalHook(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusConnectionPrivate::SignalHook back gives a
      copy the ritual made for Python, in a new cute
      QDBusConnectionPrivate::SignalHook.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusConnectionPrivate::SignalHook'

    #  Qt's '~QDBusConnectionPrivate::SignalHook()'. Naming it makes this a
    #  value class: Python owns every C++ QDBusConnectionPrivate::SignalHook
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QDBusConnectionPrivate10SignalHookD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusConnectionPrivate::SignalHook, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    service = Field()
    path = Field()
    signature = Field()
    obj = Field()
    midx = Field()
    params = Field()
    matchRule = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @service.GET
    def _getService(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::service'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::SignalHook::service
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook7service',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::path'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::SignalHook::path
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook4path',
      )

    @signature.GET
    def _getSignature(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::signature'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::SignalHook::signature
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook9signature',
      )

    @obj.GET
    def _getObj(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QDBusConnectionPrivate::SignalHook::obj'.
      """
      #  reads the data member QObject *
      #      QDBusConnectionPrivate::SignalHook::obj
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook3obj',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @midx.GET
    def _getMidx(self) -> int:
      """
      Reads Qt's data member 'int QDBusConnectionPrivate::SignalHook::midx'.
      """
      #  reads the data member int QDBusConnectionPrivate::SignalHook::midx
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook4midx',
      )

    @params.GET
    def _getParams(self) -> QList[QMetaType]:
      """
      Reads Qt's data member 'QList<QMetaType>
      QDBusConnectionPrivate::SignalHook::params' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QDBusConnectionPrivate::SignalHook. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QMetaType>
      #      QDBusConnectionPrivate::SignalHook::params
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook6params',
      )
      from ..QtCore import QMetaType
      return QList[QMetaType]._cuteInside(address, self)

    @matchRule.GET
    def _getMatchRule(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QDBusConnectionPrivate::SignalHook::matchRule' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QDBusConnectionPrivate::SignalHook. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QDBusConnectionPrivate::SignalHook::matchRule
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate10SignalHook9matchRule',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @service.SET
    def _setService(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::service'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('service', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::SignalHook::service
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook7service', value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::path'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::SignalHook::path
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook4path', value,
      )

    @signature.SET
    def _setSignature(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::SignalHook::signature'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('signature', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::SignalHook::signature
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook9signature', value,
      )

    @obj.SET
    def _setObj(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QDBusConnectionPrivate::SignalHook::obj'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('obj', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QDBusConnectionPrivate::SignalHook::obj
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook3obj',
          self._addressOf(value, 'QObject'),
      )

    @midx.SET
    def _setMidx(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDBusConnectionPrivate::SignalHook::midx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('midx', value, int)
      #  writes the data member int QDBusConnectionPrivate::SignalHook::midx
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook4midx', value,
      )

    @params.SET
    def _setParams(self, value: QList[QMetaType]) -> None:
      """
      Writes Qt's data member 'QList<QMetaType>
      QDBusConnectionPrivate::SignalHook::params'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaType
      if isinstance(value, (list, tuple)):
        value = QList[QMetaType](value)
      if not isinstance(value, QList[QMetaType]):
        raise TypeException('params', value, QList[QMetaType])
      #  writes the data member QList<QMetaType>
      #      QDBusConnectionPrivate::SignalHook::params
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook6params',
          self._valueOf(value),
      )

    @matchRule.SET
    def _setMatchRule(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QDBusConnectionPrivate::SignalHook::matchRule'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('matchRule', value, QByteArray)
      #  writes the data member QByteArray
      #      QDBusConnectionPrivate::SignalHook::matchRule
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate10SignalHook9matchRule',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SignalHook:
      """
      Gives a new QDBusConnectionPrivate::SignalHook made by Qt's copy
      constructor: a C++ QDBusConnectionPrivate::SignalHook of its own, which
      Python owns, holding what this one holds.
      """
      return QDBusConnectionPrivate.SignalHook(self)

    def __deepcopy__(self, memo: dict) -> SignalHook:
      """As '__copy__': C++ copies a QDBusConnectionPrivate::SignalHook whole."""
      return QDBusConnectionPrivate.SignalHook(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::SignalHook::SignalHook()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-signalhook.html
      """
      #  QDBusConnectionPrivate::SignalHook::SignalHook()
      self._noteCreation(
          QDBusConnectionPrivate.SignalHook, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN22QDBusConnectionPrivate10SignalHookC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusConnectionPrivate.SignalHook) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::SignalHook::SignalHook(const
      QDBusConnectionPrivate::SignalHook &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-signalhook.html

      Parameters
      ----------

      other : QDBusConnectionPrivate.SignalHook
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::SignalHook, which stays Python's own.
      """
      #  QDBusConnectionPrivate::SignalHook::SignalHook(const
      #      QDBusConnectionPrivate::SignalHook &other)
      self._noteCreation(
          QDBusConnectionPrivate.SignalHook, lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate10SignalHookC1ERKS0_',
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

  class WatchedServiceData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusConnectionPrivate::WatchedServiceData: a plain
    Python object standing in front of one C++
    QDBusConnectionPrivate::WatchedServiceData.

    C++ hands a QDBusConnectionPrivate::WatchedServiceData around as a copy,
    so every C++ QDBusConnectionPrivate::WatchedServiceData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QDBusConnectionPrivate::WatchedServiceData yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QDBusConnectionPrivate::WatchedServiceData that Python can read are
    attributes, 2 in all: 'owner', 'refcount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QDBusConnectionPrivate::WatchedServiceData::~WatchedServiceData()':
      the destructor: Python removes its C++
      QDBusConnectionPrivate::WatchedServiceData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QDBusConnectionPrivate::WatchedServiceData is created at the
      first use, not by 'QDBusConnectionPrivate::WatchedServiceData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusConnectionPrivate::WatchedServiceData back
      gives a copy the ritual made for Python, in a new cute
      QDBusConnectionPrivate::WatchedServiceData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusConnectionPrivate::WatchedServiceData'

    #  What C++ makes a QDBusConnectionPrivate::WatchedServiceData of,
    #  unasked, where a QDBusConnectionPrivate::WatchedServiceData is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QDBusConnectionPrivate::WatchedServiceData is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('str',)

    #  Qt's '~QDBusConnectionPrivate::WatchedServiceData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QDBusConnectionPrivate::WatchedServiceData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusConnectionPrivate::WatchedServiceData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    owner = Field()
    refcount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @owner.GET
    def _getOwner(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusConnectionPrivate::WatchedServiceData::owner'.
      """
      #  reads the data member QString
      #      QDBusConnectionPrivate::WatchedServiceData::owner
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate18WatchedServiceData5owner',
      )

    @refcount.GET
    def _getRefcount(self) -> int:
      """
      Reads Qt's data member 'int
      QDBusConnectionPrivate::WatchedServiceData::refcount'.
      """
      #  reads the data member int
      #      QDBusConnectionPrivate::WatchedServiceData::refcount
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate18WatchedServiceData8refcount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @owner.SET
    def _setOwner(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusConnectionPrivate::WatchedServiceData::owner'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('owner', value, str)
      #  writes the data member QString
      #      QDBusConnectionPrivate::WatchedServiceData::owner
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate18WatchedServiceData5owner',
          value,
      )

    @refcount.SET
    def _setRefcount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QDBusConnectionPrivate::WatchedServiceData::refcount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('refcount', value, int)
      #  writes the data member int
      #      QDBusConnectionPrivate::WatchedServiceData::refcount
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate18WatchedServiceData8refcount',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WatchedServiceData:
      """
      Gives a new QDBusConnectionPrivate::WatchedServiceData made by Qt's
      copy constructor: a C++ QDBusConnectionPrivate::WatchedServiceData of
      its own, which Python owns, holding what this one holds.
      """
      return QDBusConnectionPrivate.WatchedServiceData(self)

    def __deepcopy__(self, memo: dict) -> WatchedServiceData:
      """As '__copy__': C++ copies a QDBusConnectionPrivate::WatchedServiceData whole."""
      return QDBusConnectionPrivate.WatchedServiceData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-watchedservicedata.html
      """
      #  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData()
      self._noteCreation(
          QDBusConnectionPrivate.WatchedServiceData,
          lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1Ev',
          ))

    @overload(str)
    @overload(str, int)
    def __init__(self, owner: str, refcount: int = 0) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
      QString &owner, int refcount)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-watchedservicedata.html

      Parameters
      ----------

      owner : str
        Passed on as it is: a QString is made of it for the call.

      refcount : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
      #      QString &owner, int refcount)
      self._noteCreation(
          QDBusConnectionPrivate.WatchedServiceData,
          lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1ERK7Q'
              'Stringi',
              owner, refcount,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QDBusConnectionPrivate.WatchedServiceData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
      QDBusConnectionPrivate::WatchedServiceData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-watchedservicedata.html

      Parameters
      ----------

      other : QDBusConnectionPrivate.WatchedServiceData
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::WatchedServiceData, which stays Python's own.
      """
      #  QDBusConnectionPrivate::WatchedServiceData::WatchedServiceData(const
      #      QDBusConnectionPrivate::WatchedServiceData &other)
      self._noteCreation(
          QDBusConnectionPrivate.WatchedServiceData,
          lambda: Rituals.callFrom(
              'QtDBus',
              'ritual_ZN22QDBusConnectionPrivate18WatchedServiceDataC1ERKS0'
              '_',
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

  class Watcher(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusConnectionPrivate::Watcher: a plain Python
    object standing in front of one C++ QDBusConnectionPrivate::Watcher.

    C++ hands a QDBusConnectionPrivate::Watcher around as a copy, so every
    C++ QDBusConnectionPrivate::Watcher behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QDBusConnectionPrivate::Watcher yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusConnectionPrivate::Watcher that Python can read are attributes, 3 in
    all: 'watch', 'read', 'write'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusConnectionPrivate::Watcher::~Watcher()': the destructor:
      Python removes its C++ QDBusConnectionPrivate::Watcher by it, and has
      no other use for it.
    - Qt's 'writes the data member DBusWatch *
      QDBusConnectionPrivate::Watcher::watch': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QDBusConnectionPrivate::Watcher is created at the first use,
      not by 'QDBusConnectionPrivate::Watcher(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusConnectionPrivate::Watcher back gives a copy
      the ritual made for Python, in a new cute
      QDBusConnectionPrivate::Watcher.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusConnectionPrivate::Watcher'

    #  Qt's '~QDBusConnectionPrivate::Watcher()'. Naming it makes this a
    #  value class: Python owns every C++ QDBusConnectionPrivate::Watcher
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QDBusConnectionPrivate7WatcherD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusConnectionPrivate::Watcher, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    watch = Field()
    read = Field()
    write = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @watch.GET
    def _getWatch(self) -> Optional[int]:
      """
      Reads Qt's data member 'DBusWatch *
      QDBusConnectionPrivate::Watcher::watch'.
      """
      #  reads the data member DBusWatch *
      #      QDBusConnectionPrivate::Watcher::watch
      return self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate7Watcher5watch',
      )

    @read.GET
    def _getRead(self) -> Optional[QSocketNotifier]:
      """
      Reads Qt's data member 'QSocketNotifier *
      QDBusConnectionPrivate::Watcher::read'.
      """
      #  reads the data member QSocketNotifier *
      #      QDBusConnectionPrivate::Watcher::read
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate7Watcher4read',
      )
      from ..QtCore import QSocketNotifier
      return QSocketNotifier._cuteAt(address)

    @write.GET
    def _getWrite(self) -> Optional[QSocketNotifier]:
      """
      Reads Qt's data member 'QSocketNotifier *
      QDBusConnectionPrivate::Watcher::write'.
      """
      #  reads the data member QSocketNotifier *
      #      QDBusConnectionPrivate::Watcher::write
      address = self.uglySide.call(
          'ritual_get_22QDBusConnectionPrivate7Watcher5write',
      )
      from ..QtCore import QSocketNotifier
      return QSocketNotifier._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @read.SET
    def _setRead(self, value: QSocketNotifier) -> None:
      """
      Writes Qt's data member 'QSocketNotifier *
      QDBusConnectionPrivate::Watcher::read'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QSocketNotifier
      if not isinstance(value, (QSocketNotifier, NoneType)):
        raise TypeException('read', value, QSocketNotifier, NoneType)
      #  writes the data member QSocketNotifier *
      #      QDBusConnectionPrivate::Watcher::read
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate7Watcher4read',
          self._addressOf(value),
      )

    @write.SET
    def _setWrite(self, value: QSocketNotifier) -> None:
      """
      Writes Qt's data member 'QSocketNotifier *
      QDBusConnectionPrivate::Watcher::write'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QSocketNotifier
      if not isinstance(value, (QSocketNotifier, NoneType)):
        raise TypeException('write', value, QSocketNotifier, NoneType)
      #  writes the data member QSocketNotifier *
      #      QDBusConnectionPrivate::Watcher::write
      self.uglySide.call(
          'ritual_set_22QDBusConnectionPrivate7Watcher5write',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Watcher:
      """
      Gives a new QDBusConnectionPrivate::Watcher made by Qt's copy
      constructor: a C++ QDBusConnectionPrivate::Watcher of its own, which
      Python owns, holding what this one holds.
      """
      return QDBusConnectionPrivate.Watcher(self)

    def __deepcopy__(self, memo: dict) -> Watcher:
      """As '__copy__': C++ copies a QDBusConnectionPrivate::Watcher whole."""
      return QDBusConnectionPrivate.Watcher(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::Watcher::Watcher()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-watcher.html#Watcher
      """
      #  QDBusConnectionPrivate::Watcher::Watcher()
      self._noteCreation(
          QDBusConnectionPrivate.Watcher, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN22QDBusConnectionPrivate7WatcherC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QDBusConnectionPrivate.Watcher) -> None:
      """
      Notes what was given, for Qt's
      'QDBusConnectionPrivate::Watcher::Watcher(const
      QDBusConnectionPrivate::Watcher &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusconnectionprivate-watcher.html#Watcher

      Parameters
      ----------

      other : QDBusConnectionPrivate.Watcher
        Passed on as a value: Qt reads the C++
        QDBusConnectionPrivate::Watcher, which stays Python's own.
      """
      #  QDBusConnectionPrivate::Watcher::Watcher(const
      #      QDBusConnectionPrivate::Watcher &other)
      self._noteCreation(
          QDBusConnectionPrivate.Watcher, lambda: Rituals.callFrom(
              'QtDBus', 'ritual_ZN22QDBusConnectionPrivate7WatcherC1ERKS0_',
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
  @overload(QObject, QByteArray, QList[QMetaType], str)
  @overload(NoneType, QByteArray, QList[QMetaType], str)
  def findSlot(
      obj: Optional[QObject],
      normalizedName: QByteArray,
      params: QList[QMetaType],
      errorMsg: str,
  ) -> Tuple[int, QList[QMetaType], str]:
    """
    Calls Qt's 'int QDBusConnectionPrivate::findSlot(QObject *obj, const
    QByteArray &normalizedName, QList<QMetaType> &params, QString
    &errorMsg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#findSlot

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    normalizedName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    params : QList[QMetaType]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    errorMsg : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[int, QList[QMetaType], str]
      What Qt gave back. Then what Qt left in 'params' and 'errorMsg'.
    """
    #  int QDBusConnectionPrivate::findSlot(QObject *obj, const QByteArray
    #      &normalizedName, QList<QMetaType> &params, QString &errorMsg)
    errorMsg = Rituals.holdText(errorMsg)
    given = Rituals.callFrom(
        'QtDBus',
        'ritual_ZN22QDBusConnectionPrivate8findSlotEP7QObjectRK10QByteArray'
        'R5QListI9QMetaTypeER7QString',
        CuteMixin._addressOf(obj, 'QObject'),
        CuteMixin._valueOf(normalizedName), CuteMixin._valueOf(params),
        errorMsg,
    )
    return given, params, Rituals.releaseText(errorMsg)

  @staticmethod
  @overload(
      SignalHook, str, str, str, str, str, ArgMatchRules, QObject, str, int,
      bool, str,
  )
  @overload(
      SignalHook, str, str, str, str, str, ArgMatchRules, QObject, NoneType,
      int, bool, str,
  )
  @overload(
      SignalHook, str, str, str, str, str, ArgMatchRules, NoneType, str, int,
      bool, str,
  )
  @overload(
      SignalHook, str, str, str, str, str, ArgMatchRules, NoneType, NoneType,
      int, bool, str,
  )
  def prepareHook(
      hook: SignalHook,
      key: str,
      service: str,
      path: str,
      interface: str,
      name: str,
      argMatch: ArgMatchRules,
      receiver: Optional[QObject],
      signal: Optional[str],
      minMIdx: int,
      buildSignature: bool,
      errorMsg: str,
  ) -> Tuple[bool, str, str]:
    """
    Calls Qt's 'bool
    QDBusConnectionPrivate::prepareHook(QDBusConnectionPrivate::SignalHook
    &hook, QString &key, const QString &service, const QString &path, const
    QString &interface, const QString &name, const ArgMatchRules &argMatch,
    QObject *receiver, const char *signal, int minMIdx, bool buildSignature,
    QString &errorMsg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#prepareHook

    Parameters
    ----------

    hook : SignalHook
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    key : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    service : str
      Passed on as it is: a QString is made of it for the call.

    path : str
      Passed on as it is: a QString is made of it for the call.

    interface : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    argMatch : ArgMatchRules
      Passed on as a value: Qt reads the C++
      QDBusConnectionPrivate::ArgMatchRules, which stays Python's own.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    minMIdx : int
      Passed on as it is.

    buildSignature : bool
      Passed on as it is.

    errorMsg : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[bool, str, str]
      What Qt gave back. Then what Qt left in 'key' and 'errorMsg'.
    """
    #  bool QDBusConnectionPrivate::prepareHook(QDBusConnectionPrivate::
    #      SignalHook &hook, QString &key, const QString &service, const
    #      QString &path, const QString &interface, const QString &name,
    #      const ArgMatchRules &argMatch, QObject *receiver, const char
    #      *signal, int minMIdx, bool buildSignature, QString &errorMsg)
    key = Rituals.holdText(key)
    errorMsg = Rituals.holdText(errorMsg)
    given = Rituals.callFrom(
        'QtDBus',
        'ritual_ZN22QDBusConnectionPrivate11prepareHookERNS_10SignalHookER7'
        'QStringRKS2_S5_S5_S5_RKNS_13ArgMatchRulesEP7QObjectPKcibS3_',
        CuteMixin._addressOf(hook), key, service, path, interface, name,
        CuteMixin._valueOf(argMatch), CuteMixin._addressOf(receiver,
        'QObject'), CuteMixin._bytesOf(signal), minMIdx, buildSignature,
        errorMsg,
    )
    return given, Rituals.releaseText(key), Rituals.releaseText(errorMsg)

  @staticmethod
  @overload(QDBusConnection)
  def d(q: QDBusConnection) -> Optional[QDBusConnectionPrivate]:
    """
    Calls Qt's 'QDBusConnectionPrivate *QDBusConnectionPrivate::d(const
    QDBusConnection &q)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusconnectionprivate.html#d

    Parameters
    ----------

    q : QDBusConnection
      Passed on as a value: Qt reads the C++ QDBusConnection, which stays
      Python's own.

    Returns
    -------

    Optional[QDBusConnectionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDBusConnectionPrivate *QDBusConnectionPrivate::d(const
    #      QDBusConnection &q)
    address = Rituals.callFrom(
        'QtDBus', 'ritual_ZN22QDBusConnectionPrivate1dERK15QDBusConnection',
        CuteMixin._valueOf(q),
    )
    return QDBusConnectionPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def q(connection: Optional[QDBusConnectionPrivate]) -> QDBusConnection:
    """
    Calls Qt's 'QDBusConnection
    QDBusConnectionPrivate::q(QDBusConnectionPrivate *connection)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusconnectionprivate.html#q

    Parameters
    ----------

    connection : Optional[QDBusConnectionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QDBusConnection
      A new cute QDBusConnection around the copy Qt gave back. Python owns
      it.
    """
    #  QDBusConnection QDBusConnectionPrivate::q(QDBusConnectionPrivate
    #      *connection)
    address = Rituals.callFrom(
        'QtDBus', 'ritual_ZN22QDBusConnectionPrivate1qEPS_',
        CuteMixin._addressOf(connection),
    )
    return QDBusConnection._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusConnectionPrivate'
  #  The signals Qt declares in QDBusConnectionPrivate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'dispatchStatusChanged', 'spyHooksFinished', 'messageNeedsSending',
      'serviceOwnerChanged', 'callWithCallbackFailed',
  )

  #  A C++ QDBusConnectionPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusConnectionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusConnectionPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  capabilities = Field()
  name = Field()
  baseService = Field()
  serverConnectionNames = Field()
  mode = Field()
  lastError = Field()
  serviceNames = Field()
  matchRefCounts = Field()
  rootNode = Field()
  anonymousAuthenticationAllowed = Field()
  dispatchEnabled = Field()
  isAuthenticated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QDBusConnectionPrivate::ref' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDBusConnectionPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QAtomicInt QDBusConnectionPrivate::ref
    address = self.uglySide.call('ritual_get_22QDBusConnectionPrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @capabilities.GET
  def _getCapabilities(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QDBusConnectionPrivate::capabilities'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDBusConnectionPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QDBusConnectionPrivate::capabilities
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate12capabilities',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QDBusConnectionPrivate::name'.
    """
    #  reads the data member QString QDBusConnectionPrivate::name
    return self.uglySide.call('ritual_get_22QDBusConnectionPrivate4name')

  @baseService.GET
  def _getBaseService(self) -> str:
    """
    Reads Qt's data member 'QString QDBusConnectionPrivate::baseService'.
    """
    #  reads the data member QString QDBusConnectionPrivate::baseService
    return self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate11baseService',
    )

  @serverConnectionNames.GET
  def _getServerConnectionNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QDBusConnectionPrivate::serverConnectionNames' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QDBusConnectionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QDBusConnectionPrivate::serverConnectionNames
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate21serverConnectionNames',
    )
    return QStringList._cuteInside(address, self)

  @mode.GET
  def _getMode(self) -> ConnectionMode:
    """
    Reads Qt's data member 'QDBusConnectionPrivate::ConnectionMode
    QDBusConnectionPrivate::mode'.
    """
    #  reads the data member ConnectionMode QDBusConnectionPrivate::mode
    return QDBusConnectionPrivate.ConnectionMode(self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate4mode',
    ))

  @lastError.GET
  def _getLastError(self) -> QDBusError:
    """
    Reads Qt's data member 'QDBusError QDBusConnectionPrivate::lastError' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusConnectionPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDBusError QDBusConnectionPrivate::lastError
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate9lastError',
    )
    from . import QDBusError
    return QDBusError._cuteInside(address, self)

  @serviceNames.GET
  def _getServiceNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QDBusConnectionPrivate::serviceNames'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDBusConnectionPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QDBusConnectionPrivate::serviceNames
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate12serviceNames',
    )
    return QStringList._cuteInside(address, self)

  @matchRefCounts.GET
  def _getMatchRefCounts(self) -> QHash[QByteArray, int]:
    """
    Reads Qt's data member 'QDBusConnectionPrivate::MatchRefCountHash
    QDBusConnectionPrivate::matchRefCounts' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDBusConnectionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member MatchRefCountHash
    #      QDBusConnectionPrivate::matchRefCounts
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate14matchRefCounts',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, int]._cuteInside(address, self)

  @rootNode.GET
  def _getRootNode(self) -> ObjectTreeNode:
    """
    Reads Qt's data member 'QDBusConnectionPrivate::ObjectTreeNode
    QDBusConnectionPrivate::rootNode' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDBusConnectionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member ObjectTreeNode QDBusConnectionPrivate::rootNode
    address = self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate8rootNode',
    )
    return QDBusConnectionPrivate.ObjectTreeNode._cuteInside(address, self)

  @anonymousAuthenticationAllowed.GET
  def _getAnonymousAuthenticationAllowed(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDBusConnectionPrivate::anonymousAuthenticationAllowed'.
    """
    #  reads the data member bool
    #      QDBusConnectionPrivate::anonymousAuthenticationAllowed
    return self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate30anonymousAuthenticationAllowe'
        'd',
    )

  @dispatchEnabled.GET
  def _getDispatchEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusConnectionPrivate::dispatchEnabled'.
    """
    #  reads the data member bool QDBusConnectionPrivate::dispatchEnabled
    return self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate15dispatchEnabled',
    )

  @isAuthenticated.GET
  def _getIsAuthenticated(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusConnectionPrivate::isAuthenticated'.
    """
    #  reads the data member bool QDBusConnectionPrivate::isAuthenticated
    return self.uglySide.call(
        'ritual_get_22QDBusConnectionPrivate15isAuthenticated',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDBusConnectionPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDBusConnectionPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QDBusConnectionPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def connectionCapabilities(self) -> QDBusConnection.ConnectionCapabilities:
    """
    Calls Qt's 'QDBusConnection::ConnectionCapabilities
    QDBusConnectionPrivate::connectionCapabilities() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#connectionCapabilities

    Returns
    -------

    QDBusConnection.ConnectionCapabilities
      The value standing for the combination Qt gave back.
    """
    #  QDBusConnection::ConnectionCapabilities
    #      QDBusConnectionPrivate::connectionCapabilities() const
    return QDBusConnection.ConnectionCapabilities(self.uglySide.call(
        'ritual_ZNK22QDBusConnectionPrivate22connectionCapabilitiesEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QDBusConnectionPrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QDBusConnectionPrivate::ref
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate3ref', self._valueOf(value),
    )

  @capabilities.SET
  def _setCapabilities(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    QDBusConnectionPrivate::capabilities'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('capabilities', value, QAtomicInt)
    #  writes the data member QAtomicInt QDBusConnectionPrivate::capabilities
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate12capabilities',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusConnectionPrivate::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QDBusConnectionPrivate::name
    self.uglySide.call('ritual_set_22QDBusConnectionPrivate4name', value)

  @baseService.SET
  def _setBaseService(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusConnectionPrivate::baseService'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('baseService', value, str)
    #  writes the data member QString QDBusConnectionPrivate::baseService
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate11baseService', value,
    )

  @serverConnectionNames.SET
  def _setServerConnectionNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QDBusConnectionPrivate::serverConnectionNames'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('serverConnectionNames', value, QStringList)
    #  writes the data member QStringList
    #      QDBusConnectionPrivate::serverConnectionNames
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate21serverConnectionNames',
        self._valueOf(value),
    )

  @mode.SET
  def _setMode(self, value: ConnectionMode) -> None:
    """
    Writes Qt's data member 'QDBusConnectionPrivate::ConnectionMode
    QDBusConnectionPrivate::mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QDBusConnectionPrivate.ConnectionMode):
      raise TypeException(
          'mode', value, QDBusConnectionPrivate.ConnectionMode)
    #  writes the data member ConnectionMode QDBusConnectionPrivate::mode
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate4mode', value.value,
    )

  @lastError.SET
  def _setLastError(self, value: QDBusError) -> None:
    """
    Writes Qt's data member 'QDBusError QDBusConnectionPrivate::lastError'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDBusError
    if not isinstance(value, QDBusError):
      raise TypeException('lastError', value, QDBusError)
    #  writes the data member QDBusError QDBusConnectionPrivate::lastError
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate9lastError',
        self._valueOf(value),
    )

  @serviceNames.SET
  def _setServiceNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QDBusConnectionPrivate::serviceNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('serviceNames', value, QStringList)
    #  writes the data member QStringList
    #      QDBusConnectionPrivate::serviceNames
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate12serviceNames',
        self._valueOf(value),
    )

  @matchRefCounts.SET
  def _setMatchRefCounts(self, value: QHash[QByteArray, int]) -> None:
    """
    Writes Qt's data member 'QDBusConnectionPrivate::MatchRefCountHash
    QDBusConnectionPrivate::matchRefCounts'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, int](value)
    if not isinstance(value, QHash[QByteArray, int]):
      raise TypeException('matchRefCounts', value, QHash[QByteArray, int])
    #  writes the data member MatchRefCountHash
    #      QDBusConnectionPrivate::matchRefCounts
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate14matchRefCounts',
        self._valueOf(value),
    )

  @rootNode.SET
  def _setRootNode(self, value: ObjectTreeNode) -> None:
    """
    Writes Qt's data member 'QDBusConnectionPrivate::ObjectTreeNode
    QDBusConnectionPrivate::rootNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QDBusConnectionPrivate.ObjectTreeNode):
      raise TypeException(
          'rootNode', value, QDBusConnectionPrivate.ObjectTreeNode)
    #  writes the data member ObjectTreeNode QDBusConnectionPrivate::rootNode
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate8rootNode', self._valueOf(value),
    )

  @anonymousAuthenticationAllowed.SET
  def _setAnonymousAuthenticationAllowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDBusConnectionPrivate::anonymousAuthenticationAllowed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('anonymousAuthenticationAllowed', value, bool)
    #  writes the data member bool
    #      QDBusConnectionPrivate::anonymousAuthenticationAllowed
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate30anonymousAuthenticationAllowe'
        'd',
        value,
    )

  @dispatchEnabled.SET
  def _setDispatchEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusConnectionPrivate::dispatchEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dispatchEnabled', value, bool)
    #  writes the data member bool QDBusConnectionPrivate::dispatchEnabled
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate15dispatchEnabled', value,
    )

  @isAuthenticated.SET
  def _setIsAuthenticated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusConnectionPrivate::isAuthenticated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isAuthenticated', value, bool)
    #  writes the data member bool QDBusConnectionPrivate::isAuthenticated
    self.uglySide.call(
        'ritual_set_22QDBusConnectionPrivate15isAuthenticated', value,
    )

  @overload(bool)
  def setDispatchEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::setDispatchEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#setDispatchEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QDBusConnectionPrivate::setDispatchEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate18setDispatchEnabledEb', enable,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QDBusConnectionPrivate::QDBusConnectionPrivate()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: no member named 'isDebugging' in the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.__init__' has no cute function yet. Qt's "
        "'QDBusConnectionPrivate::QDBusConnectionPrivate()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: no member named 'isDebugging' in the global "
        "namespace.")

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

  @overload(str)
  def shouldWatchService(self, service: str) -> bool:
    """
    Calls Qt's 'bool QDBusConnectionPrivate::shouldWatchService(const QString
    &service)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#shouldWatchService

    Parameters
    ----------

    service : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDBusConnectionPrivate::shouldWatchService(const QString
    #      &service)
    return self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate18shouldWatchServiceERK7QString',
        service,
    )

  @overload(str, QDBusConnection.UnregisterMode)
  def unregisterObject(
      self,
      path: str,
      mode: QDBusConnection.UnregisterMode,
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::unregisterObject(const QString
    &path, QDBusConnection::UnregisterMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#unregisterObject

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    mode : QDBusConnection.UnregisterMode
      Passed on as its number.
    """
    #  void QDBusConnectionPrivate::unregisterObject(const QString &path,
    #      QDBusConnection::UnregisterMode mode)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate16unregisterObjectERK7QStringN15Q'
        'DBusConnection14UnregisterModeE',
        path, mode.value,
    )

  @overload(str)
  def registerService(self, serviceName: str) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::registerService(const QString
    &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#registerService

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::registerService(const QString
    #      &serviceName)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate15registerServiceERK7QString',
        serviceName,
    )

  @overload(str)
  def unregisterService(self, serviceName: str) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::unregisterService(const QString
    &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#unregisterService

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::unregisterService(const QString
    #      &serviceName)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate17unregisterServiceERK7QString',
        serviceName,
    )

  @overload(int, QObject, QEvent)
  @overload(int, QObject, NoneType)
  @overload(int, NoneType, QEvent)
  @overload(int, NoneType, NoneType)
  def postEventToThread(
      self,
      action: int,
      target: Optional[QObject],
      event: Optional[QEvent],
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::postEventToThread(int action,
    QObject *target, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#postEventToThread

    Parameters
    ----------

    action : int
      Passed on as it is.

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusConnectionPrivate::postEventToThread(int action, QObject
    #      *target, QEvent *event)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate17postEventToThreadEiP7QObjectP6Q'
        'Event',
        action, self._addressOf(target, 'QObject'), self._addressOf(event),
    )

  def checkThread(self) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::checkThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#checkThread
    """
    #  void QDBusConnectionPrivate::checkThread()
    self.uglySide.call('ritual_ZN22QDBusConnectionPrivate11checkThreadEv')

  @overload(ObjectTreeNode, QSet[QObject])
  def collectAllObjects(
      self,
      node: ObjectTreeNode,
      set: QSet[QObject],
  ) -> QSet[QObject]:
    """
    Calls Qt's 'void QDBusConnectionPrivate::collectAllObjects(ObjectTreeNode
    &node, QSet<QObject *> &set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#collectAllObjects

    Parameters
    ----------

    node : ObjectTreeNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    set : QSet[QObject]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QSet[QObject]
      What Qt left in 'set', in that order.
    """
    #  void QDBusConnectionPrivate::collectAllObjects(ObjectTreeNode &node,
    #      QSet<QObject *> &set)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate17collectAllObjectsERNS_14ObjectT'
        'reeNodeER4QSetIP7QObjectE',
        self._addressOf(node), self._valueOf(set),
    )
    return set

  @overload(str)
  def isServiceRegisteredByThread(self, serviceName: str) -> bool:
    """
    Calls Qt's 'bool
    QDBusConnectionPrivate::isServiceRegisteredByThread(const QString
    &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDBusConnectionPrivate::isServiceRegisteredByThread(const QString
    #      &serviceName)
    return self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate27isServiceRegisteredByThreadERK7'
        'QString',
        serviceName,
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, e: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::timerEvent(QTimerEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#timerEvent

    Parameters
    ----------

    e : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusConnectionPrivate::timerEvent(QTimerEvent *e)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate10timerEventEP11QTimerEvent',
        self._addressOf(e),
    )

  def doDispatch(self) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::doDispatch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#doDispatch
    """
    #  void QDBusConnectionPrivate::doDispatch()
    self.uglySide.call('ritual_ZN22QDBusConnectionPrivate10doDispatchEv')

  @overload(int)
  def socketRead(self, fd: int) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::socketRead(qintptr a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#socketRead

    Parameters
    ----------

    fd : int
      Passed on as it is.
    """
    #  void QDBusConnectionPrivate::socketRead(qintptr a0)
    self.uglySide.call('ritual_ZN22QDBusConnectionPrivate10socketReadEx', fd)

  @overload(int)
  def socketWrite(self, fd: int) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::socketWrite(qintptr a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#socketWrite

    Parameters
    ----------

    fd : int
      Passed on as it is.
    """
    #  void QDBusConnectionPrivate::socketWrite(qintptr a0)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate11socketWriteEx', fd,
    )

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::objectDestroyed(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#objectDestroyed

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusConnectionPrivate::objectDestroyed(QObject *o)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate15objectDestroyedEP7QObject',
        self._addressOf(o, 'QObject'),
    )

  @overload(QObject, QMetaObject, int, QList[QVariant])
  @overload(QObject, NoneType, int, QList[QVariant])
  @overload(NoneType, QMetaObject, int, QList[QVariant])
  @overload(NoneType, NoneType, int, QList[QVariant])
  def relaySignal(
      self,
      obj: Optional[QObject],
      mo: Optional[QMetaObject],
      signalId: int,
      args: QList[QVariant],
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::relaySignal(QObject *obj, const
    QMetaObject *a1, int signalId, const QVariantList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#relaySignal

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mo : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalId : int
      Passed on as it is.

    args : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDBusConnectionPrivate::relaySignal(QObject *obj, const
    #      QMetaObject *a1, int signalId, const QVariantList &args)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate11relaySignalEP7QObjectPK11QMetaO'
        'bjectiRK5QListI8QVariantE',
        self._addressOf(obj, 'QObject'), self._addressOf(mo, 'QMetaObject'),
        signalId, self._valueOf(args),
    )

  @overload(str, str, str)
  def serviceOwnerChangedNoLock(
      self,
      name: str,
      oldOwner: str,
      newOwner: str,
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::serviceOwnerChangedNoLock(const
    QString &name, const QString &oldOwner, const QString &newOwner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    oldOwner : str
      Passed on as it is: a QString is made of it for the call.

    newOwner : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::serviceOwnerChangedNoLock(const QString
    #      &name, const QString &oldOwner, const QString &newOwner)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate25serviceOwnerChangedNoLockERK7QS'
        'tringS2_S2_',
        name, oldOwner, newOwner,
    )

  @overload(str)
  def registerServiceNoLock(self, serviceName: str) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::registerServiceNoLock(const
    QString &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#registerServiceNoLock

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::registerServiceNoLock(const QString
    #      &serviceName)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate21registerServiceNoLockERK7QStrin'
        'g',
        serviceName,
    )

  @overload(str)
  def unregisterServiceNoLock(self, serviceName: str) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::unregisterServiceNoLock(const
    QString &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::unregisterServiceNoLock(const QString
    #      &serviceName)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate23unregisterServiceNoLockERK7QStr'
        'ing',
        serviceName,
    )

  def handleDBusDisconnection(self) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::handleDBusDisconnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html
    """
    #  void QDBusConnectionPrivate::handleDBusDisconnection()
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate23handleDBusDisconnectionEv',
    )

  def dispatchStatusChanged(self) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::dispatchStatusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#dispatchStatusChanged
    """
    #  void QDBusConnectionPrivate::dispatchStatusChanged()
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate21dispatchStatusChangedEv',
    )

  @overload(QDBusMessage)
  def spyHooksFinished(self, msg: QDBusMessage) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::spyHooksFinished(const
    QDBusMessage &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#spyHooksFinished

    Parameters
    ----------

    msg : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  void QDBusConnectionPrivate::spyHooksFinished(const QDBusMessage &msg)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate16spyHooksFinishedERK12QDBusMessa'
        'ge',
        self._valueOf(msg),
    )

  @overload(QDBusPendingCallPrivate, object)
  @overload(NoneType, object)
  @overload(QDBusPendingCallPrivate, object, int)
  @overload(NoneType, object, int)
  def messageNeedsSending(
      self,
      pcall: Optional[QDBusPendingCallPrivate],
      msg: object,
      timeout: int = -1,
  ) -> None:
    """
    Calls Qt's 'void
    QDBusConnectionPrivate::messageNeedsSending(QDBusPendingCallPrivate
    *pcall, void *msg, int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#messageNeedsSending

    Parameters
    ----------

    pcall : Optional[QDBusPendingCallPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    msg : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    timeout : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QDBusConnectionPrivate::messageNeedsSending(
    #      QDBusPendingCallPrivate *pcall, void *msg, int timeout)
    msg = self._memoryOf(msg, None, True)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate19messageNeedsSendingEP23QDBusPen'
        'dingCallPrivatePvi',
        self._addressOf(pcall), msg[0], timeout,
    )

  @overload(str, str, str)
  def serviceOwnerChanged(
      self,
      name: str,
      oldOwner: str,
      newOwner: str,
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::serviceOwnerChanged(const
    QString &name, const QString &oldOwner, const QString &newOwner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#serviceOwnerChanged

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    oldOwner : str
      Passed on as it is: a QString is made of it for the call.

    newOwner : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusConnectionPrivate::serviceOwnerChanged(const QString &name,
    #      const QString &oldOwner, const QString &newOwner)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate19serviceOwnerChangedERK7QStringS'
        '2_S2_',
        name, oldOwner, newOwner,
    )

  @overload(QDBusError, QDBusMessage)
  def callWithCallbackFailed(
      self,
      error: QDBusError,
      message: QDBusMessage,
  ) -> None:
    """
    Calls Qt's 'void QDBusConnectionPrivate::callWithCallbackFailed(const
    QDBusError &error, const QDBusMessage &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusconnectionprivate.html#callWithCallbackFailed

    Parameters
    ----------

    error : QDBusError
      Passed on as a value: Qt reads the C++ QDBusError, which stays Python's
      own.

    message : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  void QDBusConnectionPrivate::callWithCallbackFailed(const QDBusError
    #      &error, const QDBusMessage &message)
    self.uglySide.call(
        'ritual_ZN22QDBusConnectionPrivate22callWithCallbackFailedERK10QDBu'
        'sErrorRK12QDBusMessage',
        self._valueOf(error), self._valueOf(message),
    )

  @staticmethod
  def activateCall(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::activateCall(QObject *object,
    QDBusConnection::RegisterOptions flags, const QDBusMessage &msg)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no member named 'findSlot' in the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.activateCall' has no cute function yet. "
        "Qt's 'bool QDBusConnectionPrivate::activateCall(QObject *object, "
        "QDBusConnection::RegisterOptions flags, const QDBusMessage &msg)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: no member named 'findSlot' in the "
        "global namespace.")

  @staticmethod
  def activateInternalFilters(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::activateInternalFilters(const
    ObjectTreeNode &node, const QDBusMessage &msg)': leans on
    'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode const&,
    QDBusMessage const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.activateInternalFilters' has no cute "
        "function yet. Qt's 'bool "
        "QDBusConnectionPrivate::activateInternalFilters(const "
        "ObjectTreeNode &node, const QDBusMessage &msg)': leans on "
        "'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode "
        "const&, QDBusMessage const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def activateObject(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::activateObject(ObjectTreeNode &node,
    const QDBusMessage &msg, int pathStartPos)': leans on
    'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode const&,
    QDBusMessage const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.activateObject' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::activateObject(ObjectTreeNode "
        "&node, const QDBusMessage &msg, int pathStartPos)': leans on "
        "'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode "
        "const&, QDBusMessage const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def activateSignal(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::activateSignal(const SignalHook &hook,
    const QDBusMessage &msg)': leans on
    'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage const&,
    QList<QMetaType> const&, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.activateSignal' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::activateSignal(const SignalHook "
        "&hook, const QDBusMessage &msg)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def addSignalHook(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::addSignalHook(const QString &key,
    const SignalHook &hook)': leans on
    'QDBusConnectionPrivate::addSignalHookImpl(QString const&,
    QDBusConnectionPrivate::SignalHook const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.addSignalHook' has no cute function yet. "
        "Qt's 'bool QDBusConnectionPrivate::addSignalHook(const QString "
        "&key, const SignalHook &hook)': leans on "
        "'QDBusConnectionPrivate::addSignalHookImpl(QString const&, "
        "QDBusConnectionPrivate::SignalHook const&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def addSignalHookImpl(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::addSignalHookImpl(const QString &key,
    const SignalHook &hook)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: no member named
    'isDebugging' in the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.addSignalHookImpl' has no cute function "
        "yet. Qt's 'bool QDBusConnectionPrivate::addSignalHookImpl(const "
        "QString &key, const SignalHook &hook)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: no member named 'isDebugging' in the global namespace.")

  @staticmethod
  def closeConnection(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::closeConnection()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: no member named 'isDebugging' in the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.closeConnection' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::closeConnection()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: no member named 'isDebugging' in the "
        "global namespace.")

  @staticmethod
  def connectRelay(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::connectRelay(const QString &service,
    const QString &path, const QString &interface, QDBusAbstractInterface
    *receiver, const QMetaMethod &signal)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'dbusIntegration'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.connectRelay' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::connectRelay(const QString "
        "&service, const QString &path, const QString &interface, "
        "QDBusAbstractInterface *receiver, const QMetaMethod &signal)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'dbusIntegration'.")

  @staticmethod
  def connectSignal(*__, **_) -> Never:
    """
    - Qt's 'bool QDBusConnectionPrivate::connectSignal(const QString
      &service, const QString &path, const QString &interface, const QString
      &name, const ArgMatchRules &argumentMatch, const QString &signature,
      QObject *receiver, const char *slot)': Qt's library has no name for it,
      and its code in Qt's source does not compile apart from its file: use
      of undeclared identifier 'dbusIntegration'.
    - Qt's 'bool QDBusConnectionPrivate::connectSignal(const QString
      &service, const QString &path, const QString &interface, const QString
      &name, const QStringList &argumentMatch, const QString &signature,
      QObject *receiver, const char *slot)': leans on
      'QDBusConnectionPrivate::connectSignal(QString const&, QString const&,
      QString const&, QString const&, QDBusConnectionPrivate::ArgMatchRules
      const&, QString const&, QObject*, char const*)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.connectSignal' has no cute function yet. "
        "Qt's 'bool QDBusConnectionPrivate::connectSignal(const QString "
        "&service, const QString &path, const QString &interface, const "
        "QString &name, const ArgMatchRules &argumentMatch, const QString "
        "&signature, QObject *receiver, const char *slot)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'dbusIntegration'. Qt's 'bool "
        "QDBusConnectionPrivate::connectSignal(const QString &service, "
        "const QString &path, const QString &interface, const QString "
        "&name, const QStringList &argumentMatch, const QString &signature, "
        "QObject *receiver, const char *slot)': leans on "
        "'QDBusConnectionPrivate::connectSignal(QString const&, QString "
        "const&, QString const&, QString const&, "
        "QDBusConnectionPrivate::ArgMatchRules const&, QString const&, "
        "QObject*, char const*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def createBusService(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::createBusService()': leans on
    'QDBusConnectionPrivate::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.createBusService' has no cute function "
        "yet. Qt's 'void QDBusConnectionPrivate::createBusService()': leans "
        "on 'QDBusConnectionPrivate::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def deliverCall(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::deliverCall(QObject *object, const
    QDBusMessage &msg, const QList<QMetaType> &metaTypes, int slotIdx)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no member named 'isDebugging' in the global
    namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.deliverCall' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::deliverCall(QObject *object, "
        "const QDBusMessage &msg, const QList<QMetaType> &metaTypes, int "
        "slotIdx)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'isDebugging' in the global namespace.")

  @staticmethod
  def disconnectRelay(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::disconnectRelay(const QString
    &service, const QString &path, const QString &interface,
    QDBusAbstractInterface *receiver, const QMetaMethod &signal)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'dbusIntegration'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.disconnectRelay' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::disconnectRelay(const QString "
        "&service, const QString &path, const QString &interface, "
        "QDBusAbstractInterface *receiver, const QMetaMethod &signal)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'dbusIntegration'.")

  @staticmethod
  def disconnectSignal(*__, **_) -> Never:
    """
    - Qt's 'bool QDBusConnectionPrivate::disconnectSignal(const QString
      &service, const QString &path, const QString &interface, const QString
      &name, const ArgMatchRules &argumentMatch, const QString &signature,
      QObject *receiver, const char *slot)': Qt's library has no name for it,
      and its code in Qt's source does not compile apart from its file: use
      of undeclared identifier 'dbusIntegration'.
    - Qt's 'bool QDBusConnectionPrivate::disconnectSignal(const QString
      &service, const QString &path, const QString &interface, const QString
      &name, const QStringList &argumentMatch, const QString &signature,
      QObject *receiver, const char *slot)': leans on
      'QDBusConnectionPrivate::disconnectSignal(QString const&, QString
      const&, QString const&, QString const&,
      QDBusConnectionPrivate::ArgMatchRules const&, QString const&, QObject*,
      char const*)', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.disconnectSignal' has no cute function "
        "yet. Qt's 'bool QDBusConnectionPrivate::disconnectSignal(const "
        "QString &service, const QString &path, const QString &interface, "
        "const QString &name, const ArgMatchRules &argumentMatch, const "
        "QString &signature, QObject *receiver, const char *slot)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'dbusIntegration'. Qt's 'bool "
        "QDBusConnectionPrivate::disconnectSignal(const QString &service, "
        "const QString &path, const QString &interface, const QString "
        "&name, const QStringList &argumentMatch, const QString &signature, "
        "QObject *receiver, const char *slot)': leans on "
        "'QDBusConnectionPrivate::disconnectSignal(QString const&, QString "
        "const&, QString const&, QString const&, "
        "QDBusConnectionPrivate::ArgMatchRules const&, QString const&, "
        "QObject*, char const*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def enableDispatchDelayed(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::enableDispatchDelayed(QObject
    *context)': leans on 'QDBusConnectionPrivate::dispatchStatusChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.enableDispatchDelayed' has no cute "
        "function yet. Qt's 'void "
        "QDBusConnectionPrivate::enableDispatchDelayed(QObject *context)': "
        "leans on 'QDBusConnectionPrivate::dispatchStatusChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def findMetaObject(*__, **_) -> Never:
    """
    Qt's 'QDBusMetaObject *QDBusConnectionPrivate::findMetaObject(const
    QString &service, const QString &path, const QString &interface,
    QDBusError &error)': leans on
    'QDBusConnectionPrivate::sendWithReply(QDBusMessage const&,
    QDBus::CallMode, int)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.findMetaObject' has no cute function yet. "
        "Qt's 'QDBusMetaObject "
        "*QDBusConnectionPrivate::findMetaObject(const QString &service, "
        "const QString &path, const QString &interface, QDBusError "
        "&error)': leans on "
        "'QDBusConnectionPrivate::sendWithReply(QDBusMessage const&, "
        "QDBus::CallMode, int)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def getNameOwner(*__, **_) -> Never:
    """
    Qt's 'QString QDBusConnectionPrivate::getNameOwner(const QString
    &service)': leans on 'qdbus_resolve_me(char const*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.getNameOwner' has no cute function yet. "
        "Qt's 'QString QDBusConnectionPrivate::getNameOwner(const QString "
        "&service)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def getNameOwnerNoCache(*__, **_) -> Never:
    """
    Qt's 'QString QDBusConnectionPrivate::getNameOwnerNoCache(const QString
    &service)': leans on 'qdbus_resolve_me(char const*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.getNameOwnerNoCache' has no cute function "
        "yet. Qt's 'QString "
        "QDBusConnectionPrivate::getNameOwnerNoCache(const QString "
        "&service)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def handleAuthentication(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::handleAuthentication()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: no member named 'connectionCapabilities' in the global
    namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.handleAuthentication' has no cute function "
        "yet. Qt's 'void QDBusConnectionPrivate::handleAuthentication()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: no member named "
        "'connectionCapabilities' in the global namespace.")

  @staticmethod
  def handleError(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::handleError(const QDBusErrorInternal
    &error)': leans on 'qdbus_resolve_me(char const*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.handleError' has no cute function yet. "
        "Qt's 'bool QDBusConnectionPrivate::handleError(const "
        "QDBusErrorInternal &error)': leans on 'qdbus_resolve_me(char "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def handleMessage(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::handleMessage(const QDBusMessage
    &msg)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: no member named 'isDebugging' in the
    global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.handleMessage' has no cute function yet. "
        "Qt's 'bool QDBusConnectionPrivate::handleMessage(const "
        "QDBusMessage &msg)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: no member "
        "named 'isDebugging' in the global namespace.")

  @staticmethod
  def handleObjectCall(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::handleObjectCall(const QDBusMessage
    &message)': leans on
    'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode const&,
    QDBusMessage const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.handleObjectCall' has no cute function "
        "yet. Qt's 'void QDBusConnectionPrivate::handleObjectCall(const "
        "QDBusMessage &message)': leans on "
        "'qDBusPropertyGetAll(QDBusConnectionPrivate::ObjectTreeNode "
        "const&, QDBusMessage const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def handleSignal(*__, **_) -> Never:
    """
    - Qt's 'void QDBusConnectionPrivate::handleSignal(const QString &key,
      const QDBusMessage &msg)': leans on
      'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage const&,
      QList<QMetaType> const&, int)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusConnectionPrivate::handleSignal(const QDBusMessage
      &msg)': leans on 'QDBusConnectionPrivate::deliverCall(QObject*,
      QDBusMessage const&, QList<QMetaType> const&, int)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.handleSignal' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::handleSignal(const QString "
        "&key, const QDBusMessage &msg)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void QDBusConnectionPrivate::handleSignal(const "
        "QDBusMessage &msg)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def prepareReply(*__, **_) -> Never:
    """
    Qt's 'QDBusCallDeliveryEvent
    *QDBusConnectionPrivate::prepareReply(QDBusConnectionPrivate *target,
    QObject *object, int idx, const QList<QMetaType> &metaTypes, const
    QDBusMessage &msg)': leans on
    'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage const&,
    QList<QMetaType> const&, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.prepareReply' has no cute function yet. "
        "Qt's 'QDBusCallDeliveryEvent "
        "*QDBusConnectionPrivate::prepareReply(QDBusConnectionPrivate "
        "*target, QObject *object, int idx, const QList<QMetaType> "
        "&metaTypes, const QDBusMessage &msg)': leans on "
        "'QDBusConnectionPrivate::deliverCall(QObject*, QDBusMessage "
        "const&, QList<QMetaType> const&, int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def processFinishedCall(*__, **_) -> Never:
    """
    Qt's 'void
    QDBusConnectionPrivate::processFinishedCall(QDBusPendingCallPrivate
    *call)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: no member named 'isDebugging' in
    the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.processFinishedCall' has no cute function "
        "yet. Qt's 'void "
        "QDBusConnectionPrivate::processFinishedCall(QDBusPendingCallPrivate"
        " *call)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'isDebugging' in the global namespace.")

  @staticmethod
  def registerObject(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::registerObject(const ObjectTreeNode
    *node)': leans on 'QDBusAdaptorConnector::relaySignal(QObject*,
    QMetaObject const*, int, QList<QVariant> const&)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.registerObject' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::registerObject(const "
        "ObjectTreeNode *node)': leans on "
        "'QDBusAdaptorConnector::relaySignal(QObject*, QMetaObject const*, "
        "int, QList<QVariant> const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def removeSignalHook(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::removeSignalHook(const QString &key,
    const SignalHook &hook)': leans on
    'QDBusConnectionPrivate::removeSignalHookNoLock(QMultiHash<QString,
    QDBusConnectionPrivate::SignalHook>::iterator)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.removeSignalHook' has no cute function "
        "yet. Qt's 'bool QDBusConnectionPrivate::removeSignalHook(const "
        "QString &key, const SignalHook &hook)': leans on "
        "'QDBusConnectionPrivate::removeSignalHookNoLock(QMultiHash<QString,"
        " QDBusConnectionPrivate::SignalHook>::iterator)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def removeSignalHookImpl(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::removeSignalHookImpl(const QString
    &key, const SignalHook &hook)': leans on
    'QDBusConnectionPrivate::removeSignalHookNoLock(QMultiHash<QString,
    QDBusConnectionPrivate::SignalHook>::iterator)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.removeSignalHookImpl' has no cute function "
        "yet. Qt's 'bool QDBusConnectionPrivate::removeSignalHookImpl(const "
        "QString &key, const SignalHook &hook)': leans on "
        "'QDBusConnectionPrivate::removeSignalHookNoLock(QMultiHash<QString,"
        " QDBusConnectionPrivate::SignalHook>::iterator)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def removeSignalHookNoLock(*__, **_) -> Never:
    """
    Qt's 'SignalHookHash::Iterator
    QDBusConnectionPrivate::removeSignalHookNoLock(SignalHookHash::Iterator
    it)': the compiler refuses its ritual as it would be written here: use of
    undeclared identifier 'SignalHookHash'; did you mean
    'CuteQDBusConnectionPrivate::SignalHookHash'?.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.removeSignalHookNoLock' has no cute "
        "function yet. Qt's 'SignalHookHash::Iterator "
        "QDBusConnectionPrivate::removeSignalHookNoLock(SignalHookHash::Iter"
        "ator it)': the compiler refuses its ritual as it would be written "
        "here: use of undeclared identifier 'SignalHookHash'; did you mean "
        "'CuteQDBusConnectionPrivate::SignalHookHash'?.")

  @staticmethod
  def send(*__, **_) -> Never:
    """
    Qt's 'bool QDBusConnectionPrivate::send(const QDBusMessage &message)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'dbusIntegration'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.send' has no cute function yet. Qt's 'bool "
        "QDBusConnectionPrivate::send(const QDBusMessage &message)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'dbusIntegration'.")

  @staticmethod
  def sendError(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::sendError(const QDBusMessage &msg,
    QDBusError::ErrorType code)': leans on
    'QDBusConnectionPrivate::send(QDBusMessage const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.sendError' has no cute function yet. Qt's "
        "'void QDBusConnectionPrivate::sendError(const QDBusMessage &msg, "
        "QDBusError::ErrorType code)': leans on "
        "'QDBusConnectionPrivate::send(QDBusMessage const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def sendInternal(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::sendInternal(QDBusPendingCallPrivate
    *pcall, void *msg, int timeout)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'qDBusResultReceived'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.sendInternal' has no cute function yet. "
        "Qt's 'void "
        "QDBusConnectionPrivate::sendInternal(QDBusPendingCallPrivate "
        "*pcall, void *msg, int timeout)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'qDBusResultReceived'.")

  @staticmethod
  def sendWithReply(*__, **_) -> Never:
    """
    Qt's 'QDBusMessage QDBusConnectionPrivate::sendWithReply(const
    QDBusMessage &message, QDBus::CallMode mode, int timeout)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: unknown type name 'QDBusBlockingCallWatcher'; did you mean
    'QDBusPendingCallWatcher'?.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.sendWithReply' has no cute function yet. "
        "Qt's 'QDBusMessage QDBusConnectionPrivate::sendWithReply(const "
        "QDBusMessage &message, QDBus::CallMode mode, int timeout)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name "
        "'QDBusBlockingCallWatcher'; did you mean "
        "'QDBusPendingCallWatcher'?.")

  @staticmethod
  def sendWithReplyAsync(*__, **_) -> Never:
    """
    Qt's 'QDBusPendingCallPrivate
    *QDBusConnectionPrivate::sendWithReplyAsync(const QDBusMessage &message,
    QObject *receiver, const char *returnMethod, const char *errorMethod, int
    timeout)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'dbusIntegration'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.sendWithReplyAsync' has no cute function "
        "yet. Qt's 'QDBusPendingCallPrivate "
        "*QDBusConnectionPrivate::sendWithReplyAsync(const QDBusMessage "
        "&message, QObject *receiver, const char *returnMethod, const char "
        "*errorMethod, int timeout)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'dbusIntegration'.")

  @staticmethod
  def sendWithReplyLocal(*__, **_) -> Never:
    """
    Qt's 'QDBusMessage QDBusConnectionPrivate::sendWithReplyLocal(const
    QDBusMessage &message)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: no member named
    'isDebugging' in the global namespace.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.sendWithReplyLocal' has no cute function "
        "yet. Qt's 'QDBusMessage "
        "QDBusConnectionPrivate::sendWithReplyLocal(const QDBusMessage "
        "&message)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'isDebugging' in the global namespace.")

  @staticmethod
  def setConnection(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::setConnection(DBusConnection
    *connection, const QDBusErrorInternal &error)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'qDBusAddWatch'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.setConnection' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::setConnection(DBusConnection "
        "*connection, const QDBusErrorInternal &error)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'qDBusAddWatch'.")

  @staticmethod
  def setPeer(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::setPeer(DBusConnection *connection,
    const QDBusErrorInternal &error)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'qDBusAddWatch'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.setPeer' has no cute function yet. Qt's "
        "'void QDBusConnectionPrivate::setPeer(DBusConnection *connection, "
        "const QDBusErrorInternal &error)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'qDBusAddWatch'.")

  @staticmethod
  def setServer(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::setServer(QDBusServer *object,
    DBusServer *server, const QDBusErrorInternal &error)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'server_slot'.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.setServer' has no cute function yet. Qt's "
        "'void QDBusConnectionPrivate::setServer(QDBusServer *object, "
        "DBusServer *server, const QDBusErrorInternal &error)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'server_slot'.")

  @staticmethod
  def unwatchService(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::unwatchService(const QString &service,
    QDBusServiceWatcher::WatchMode mode, QObject *obj, const char *member)':
    leans on 'QDBusConnectionPrivate::disconnectSignal(QString const&,
    QString const&, QString const&, QString const&,
    QDBusConnectionPrivate::ArgMatchRules const&, QString const&, QObject*,
    char const*)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.unwatchService' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::unwatchService(const QString "
        "&service, QDBusServiceWatcher::WatchMode mode, QObject *obj, const "
        "char *member)': leans on "
        "'QDBusConnectionPrivate::disconnectSignal(QString const&, QString "
        "const&, QString const&, QString const&, "
        "QDBusConnectionPrivate::ArgMatchRules const&, QString const&, "
        "QObject*, char const*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def watchForDBusDisconnection(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::watchForDBusDisconnection()': leans on
    'QDBusConnectionPrivate::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.watchForDBusDisconnection' has no cute "
        "function yet. Qt's 'void "
        "QDBusConnectionPrivate::watchForDBusDisconnection()': leans on "
        "'QDBusConnectionPrivate::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def watchService(*__, **_) -> Never:
    """
    Qt's 'void QDBusConnectionPrivate::watchService(const QString &service,
    QDBusServiceWatcher::WatchMode mode, QObject *obj, const char *member)':
    leans on 'QDBusConnectionPrivate::connectSignal(QString const&, QString
    const&, QString const&, QString const&,
    QDBusConnectionPrivate::ArgMatchRules const&, QString const&, QObject*,
    char const*)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusConnectionPrivate.watchService' has no cute function yet. "
        "Qt's 'void QDBusConnectionPrivate::watchService(const QString "
        "&service, QDBusServiceWatcher::WatchMode mode, QObject *obj, const "
        "char *member)': leans on "
        "'QDBusConnectionPrivate::connectSignal(QString const&, QString "
        "const&, QString const&, QString const&, "
        "QDBusConnectionPrivate::ArgMatchRules const&, QString const&, "
        "QObject*, char const*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")


#  Qt's 'QHash<QString, QDBusConnectionPrivate *>', which 'QHash[str,
#  QDBusConnectionPrivate]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QHash.createSpecialization(
    str, QDBusConnectionPrivate, 'address',
    make='ritual_map_make_QHash_QString_QDBusConnectionPrivate_ptr',
    put='ritual_map_put_QHash_QString_QDBusConnectionPrivate_ptr',
    size='ritual_map_size_QHash_QString_QDBusConnectionPrivate_ptr',
    key='ritual_map_key_QHash_QString_QDBusConnectionPrivate_ptr',
    value='ritual_map_value_QHash_QString_QDBusConnectionPrivate_ptr',
    has='ritual_map_has_QHash_QString_QDBusConnectionPrivate_ptr',
    get='ritual_map_get_QHash_QString_QDBusConnectionPrivate_ptr',
    drop='ritual_map_drop_QHash_QString_QDBusConnectionPrivate_ptr',
)
