"""
QRemoteObjectNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Changes made here are
#  lost, save '_keepForRemoting', '_refuseHandler', 'registerExternalSchema',
#  written by hand on 2026-12-06, and '_madeSourceLocation',
#  'remoteObjectAdded', 'remoteObjectRemoved', the docstring of 'acquire' and
#  the class docstring, written by hand on 2026-12-12, and
#  'addClientSideConnection', written by hand on 2026-12-15, and
#  '_hostsItself' and 'acquireDynamic', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QStringList
from .. import QtRemoteObjects

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from ..QtCore import QByteArray, QIODevice, QMetaObject, QTimerEvent, QUrl
  from ..QtCore import QVariant
  from . import QAbstractItemModelReplica
  from . import QRemoteObjectAbstractPersistedStore
  from . import QRemoteObjectDynamicReplica, QRemoteObjectRegistry
  from . import QRemoteObjectReplica
else:
  QByteArray = WAIT['QByteArray']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QRemoteObjectAbstractPersistedStore = WAIT['QRemoteObjectAbstractPersistedStore']
  QRemoteObjectReplica = WAIT['QRemoteObjectReplica']
  QTimerEvent = WAIT['QTimerEvent']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectNode(QObject):
  """
  The cute side of Qt's QRemoteObjectNode: a plain Python object standing in
  front of one C++ QRemoteObjectNode.

  It is built on the cute 'QObject', as Qt's QRemoteObjectNode is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectNode that has a ritual and that Python
  can call so far, 25 names in all: 'metaObject', 'tr', 'connectToNode',
  'addClientSideConnection', 'setName', 'instances', 'acquireDynamic',
  'acquireModel', 'registryUrl', 'setRegistryUrl', 'waitForRegistry',
  'registry', 'persistedStore', 'setPersistedStore', 'lastError',
  'heartbeatInterval', 'setHeartbeatInterval', 'registryUrlChanged',
  'persistedStoreChanged', 'error', 'heartbeatIntervalChanged', 'timerEvent',
  'registerExternalSchema', 'remoteObjectAdded', 'remoteObjectRemoved'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRemoteObjectNode::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QRemoteObjectNode::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QRemoteObjectNode::~QRemoteObjectNode()': the destructor: Python
    never removes a C++ QRemoteObjectNode.

  What has no ritual
  ------------------

  4 of the 40 functions Qt declares: 2 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ QRemoteObjectNode is created at the first use, not by
    'QRemoteObjectNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QRemoteObjectNode.
  - Qt tells when it has removed the C++ QRemoteObjectNode. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QRemoteObjectNode that has no cute function yet,
    'acquire', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - The signals 'remoteObjectAdded' and 'remoteObjectRemoved' hand over
    Qt's QRemoteObjectSourceLocation, a pair, which is a tuple (name, info)
    in Python: 'node.remoteObjectAdded.emit(("Thing", info))', written by
    hand. A function connected to the signal gets the tuple (name, info);
    see 'Signal._makeLocationReader'.
  - 'registerExternalSchema', taking a handler Qt keeps, is written by hand
    on a ritual written by hand: 'node.registerExternalSchema("myschema",
    handler)', the handler any callable taking a QUrl. Python holds it as
    long as Qt keeps it, and what it raises is raised where Python was.
  """

  #  The enums Qt writes inside QRemoteObjectNode, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ErrorCode(CuteNum):
    """
    The enum 'QRemoteObjectNode::ErrorCode' of Qt, with the 13 names Qt gives
    in it.
    """

    NoError = Kee[int](0)
    RegistryNotAcquired = Kee[int](1)
    RegistryAlreadyHosted = Kee[int](2)
    NodeIsNoServer = Kee[int](3)
    ServerAlreadyCreated = Kee[int](4)
    UnintendedRegistryHosting = Kee[int](5)
    OperationNotValidOnClientNode = Kee[int](6)
    SourceNotRegistered = Kee[int](7)
    MissingObjectName = Kee[int](8)
    HostUrlInvalid = Kee[int](9)
    ProtocolMismatch = Kee[int](10)
    ListenFailed = Kee[int](11)
    SocketAccessError = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QRemoteObjectNode::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRemoteObjectNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QRemoteObjectNode2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectNode'
  #  The signals Qt declares in QRemoteObjectNode, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'remoteObjectAdded', 'remoteObjectRemoved', 'registryUrlChanged',
      'persistedStoreChanged', 'error', 'heartbeatIntervalChanged',
  )

  #  What C++ makes a QRemoteObjectNode of, unasked, where a
  #  QRemoteObjectNode is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QRemoteObjectNode is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QUrl',)

  #  A C++ QRemoteObjectNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectNode'

  #  The functions Qt calls itself that QRemoteObjectNode is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setName': (
          ('_ZN17QRemoteObjectNode7setNameERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setRegistryUrl': (
          ('_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QRemoteObjectNode::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRemoteObjectNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str)
  def instances(self, typeName: str) -> QStringList:
    """
    Calls Qt's 'QStringList QRemoteObjectNode::instances(QStringView
    typeName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#instances

    Parameters
    ----------

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QRemoteObjectNode::instances(QStringView typeName) const
    address = self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode9instancesE11QStringView', typeName,
    )
    return QStringList._cuteOwning(address)

  def registryUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QRemoteObjectNode::registryUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#registryUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QRemoteObjectNode::registryUrl() const
    address = self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode11registryUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def registry(self) -> Optional[QRemoteObjectRegistry]:
    """
    Calls Qt's 'const QRemoteObjectRegistry *QRemoteObjectNode::registry()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#registry

    Returns
    -------

    Optional[QRemoteObjectRegistry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRemoteObjectRegistry *QRemoteObjectNode::registry() const
    address = self.uglySide.call('ritual_ZNK17QRemoteObjectNode8registryEv')
    from . import QRemoteObjectRegistry
    return QRemoteObjectRegistry._cuteAt(address)

  def persistedStore(self) -> Optional[QRemoteObjectAbstractPersistedStore]:
    """
    Calls Qt's 'QRemoteObjectAbstractPersistedStore
    *QRemoteObjectNode::persistedStore() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#persistedStore

    Returns
    -------

    Optional[QRemoteObjectAbstractPersistedStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectAbstractPersistedStore
    #      *QRemoteObjectNode::persistedStore() const
    address = self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode14persistedStoreEv',
    )
    from . import QRemoteObjectAbstractPersistedStore
    return QRemoteObjectAbstractPersistedStore._cuteAt(address)

  def lastError(self) -> ErrorCode:
    """
    Calls Qt's 'ErrorCode QRemoteObjectNode::lastError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#lastError

    Returns
    -------

    ErrorCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ErrorCode(number)' gives.
    """
    #  ErrorCode QRemoteObjectNode::lastError() const
    return QRemoteObjectNode.ErrorCode(self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode9lastErrorEv',
    ))

  def heartbeatInterval(self) -> int:
    """
    Calls Qt's 'int QRemoteObjectNode::heartbeatInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#heartbeatInterval
    """
    #  int QRemoteObjectNode::heartbeatInterval() const
    return self.uglySide.call(
        'ritual_ZNK17QRemoteObjectNode17heartbeatIntervalEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QRemoteObjectNode::setName(const QString &name)
    ritual = 'ritual_ZN17QRemoteObjectNode7setNameERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRemoteObjectNode7setNameERK7QString'
    self.uglySide.call(ritual, name)

  @overload(QUrl)
  def setRegistryUrl(self, registryAddress: QUrl) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectNode::setRegistryUrl(const QUrl
    &registryAddress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#setRegistryUrl

    Parameters
    ----------

    registryAddress : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
    ritual = 'ritual_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl'
    return self.uglySide.call(ritual, self._valueOf(registryAddress))

  @overload(QRemoteObjectAbstractPersistedStore)
  @overload(NoneType)
  def setPersistedStore(
      self,
      persistedStore: Optional[QRemoteObjectAbstractPersistedStore],
  ) -> None:
    """
    Calls Qt's 'void
    QRemoteObjectNode::setPersistedStore(QRemoteObjectAbstractPersistedStore
    *persistedStore)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#setPersistedStore

    Parameters
    ----------

    persistedStore : Optional[QRemoteObjectAbstractPersistedStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectNode::setPersistedStore(
    #      QRemoteObjectAbstractPersistedStore *persistedStore)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode17setPersistedStoreEP35QRemoteObjectAb'
        'stractPersistedStore',
        self._addressOf(persistedStore),
    )

  @overload(int)
  def setHeartbeatInterval(self, interval: int) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::setHeartbeatInterval(int interval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#setHeartbeatInterval

    Parameters
    ----------

    interval : int
      Passed on as it is.
    """
    #  void QRemoteObjectNode::setHeartbeatInterval(int interval)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode20setHeartbeatIntervalEi', interval,
    )

  def _keepForRemoting(
      self,
      ritual: str,
      function: Callable,
      failing: Any,
      shape: Tuple[Any, ...],
      taking: Callable,
      *args: Any,
  ) -> Any:
    """
    Runs a ritual written by hand that hands Qt a function of Python to
    keep, on this node, and gives what the ritual gives. Written by hand,
    for 'registerExternalSchema' here and for 'proxy' and 'reverseProxy'
    of QRemoteObjectHostBase.

    The ritual is handed, after the node, the address of a function of C
    that calls the function of Python, the address of one that lets go of
    it, and a key, then 'args'. It puts them into a functor of C++, which
    Qt keeps and copies as it sees fit. Qt calling a copy has 'taking'
    turn what Qt hands over into what the function takes, always, and then
    calls the function with that. When the last copy goes, the function
    is let go: Python holds it exactly as long as Qt may call it. What the
    function raises is kept by 'Rituals.keepException', which raises it
    where Python was, and Qt is told 'failing'. While such an exception is
    kept, the function is not called, and Qt is told 'failing' at once.

    Parameters
    ----------

    ritual : str
      The ritual, of QtRemoteObjects. It calls no function of Python
      itself.

    function : Callable
      The function Qt is to call.

    failing : Any
      What Qt is told where the function raised: a bool, or None for a
      functor giving nothing.

    shape : Tuple[Any, ...]
      The types of C of the function of C, as ctypes names them: what it
      gives, None for nothing, then what the functor hands it after the
      key.

    taking : Callable
      Takes what the functor hands over after the key and gives the tuple
      of what the function is called with. It makes a cute object of a
      copy Qt hands over for Python to own, so it runs even where the
      function is not called, and raises nothing.

    *args : Any
      What the ritual takes after the three.

    Raises
    ------

    RuntimeError
      Qt has removed the node. Nothing is kept then.

    NotImplementedError
      This machine has no such ritual. Nothing is kept then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import itertools
    #  Raises for a node Qt has removed, before anything is kept.
    self._addressOf(self)
    state = globals().get('__kept_for_remoting__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each function by its key, with what Qt is told where it raises
      #  and what turns Qt's arguments into its own; the function of
      #  Python every functor calls; the function of C every functor lets
      #  go by; a function of C around the first for each shape; and the
      #  next key.
      waiting = dict()

      def call(key: int, *handed: Any) -> Any:
        """Calls the function kept under a key, for Qt."""
        kept, told, taken = waiting[key]
        handed = taken(*handed)
        if Rituals.hasKeptException():
          return told
        try:
          return kept(*handed)
        except BaseException as exception:
          Rituals.keepException(exception)
          return told

      def drop(key: int) -> None:
        """Lets go of the function kept under a key, for Qt."""
        waiting.pop(key, None)

      state = (
          waiting, call, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          dict(), itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_for_remoting__', state)
    waiting, call, drop, shapes, keys = state
    if shape not in shapes:
      shapes.setdefault(shape, ctypes.CFUNCTYPE(
          shape[0], ctypes.c_void_p, *shape[1:])(call))
    key = next(keys)
    waiting[key] = (function, failing, taking)
    try:
      return self.uglySide.call(
          ritual, ctypes.cast(shapes[shape], ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key, *args)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. Such a
      #  ritual calls no function of Python, so nothing else raises this.
      waiting.pop(key, None)
      raise

  @staticmethod
  def _refuseHandler(
      name: str,
      handler: Any,
      count: int,
      takes: str,
  ) -> None:
    """
    Refuses, before C++, a handler a ritual written by hand would hand
    Qt where the C++ compiler refuses it: one that cannot be called, or
    cannot be called with the 'count' arguments Qt hands it. A callable
    Python cannot read the parameters of, as a cute function of
    overloads, is taken. Written by hand, for 'registerExternalSchema'
    here and for 'proxy' and 'reverseProxy' of QRemoteObjectHostBase.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      'handler' cannot be called with 'count' arguments.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(handler):
      raise TypeException(name, handler, Callable)
    try:
      signature = inspect.signature(handler)
    except (TypeError, ValueError):
      return
    try:
      signature.bind(*(None,) * count)
    except TypeError:
      infoSpec = """Qt takes %s, and %r for '%s' cannot be called so: it
      is called as %s."""
      info = infoSpec % (takes, handler, name, signature)
      raise TypeError(' '.join(info.split())) from None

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QRemoteObjectNode::QRemoteObjectNode(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#QRemoteObjectNode

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRemoteObjectNode::QRemoteObjectNode(QObject *parent)
    self._noteCreation(QRemoteObjectNode, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QRemoteObjectNodeC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(QUrl)
  @overload(QUrl, QObject)
  @overload(QUrl, NoneType)
  def __init__(
      self,
      registryAddress: QUrl,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QRemoteObjectNode::QRemoteObjectNode(const QUrl
    &registryAddress, QObject *parent)' at once: Qt watches the object from
    then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#QRemoteObjectNode

    Parameters
    ----------

    registryAddress : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRemoteObjectNode::QRemoteObjectNode(const QUrl &registryAddress,
    #      QObject *parent)
    self._noteCreation(QRemoteObjectNode, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QRemoteObjectNodeC1ERK4QUrlP7QObject',
        self._valueOf(registryAddress), self._addressOf(parent),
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

  @overload(QUrl)
  def connectToNode(self, address: QUrl) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectNode::connectToNode(const QUrl &address)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#connectToNode

    Parameters
    ----------

    address : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QRemoteObjectNode::connectToNode(const QUrl &address)
    return self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode13connectToNodeERK4QUrl',
        self._valueOf(address),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def addClientSideConnection(self, ioDevice: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::addClientSideConnection(QIODevice
    *ioDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#addClientSideConnection

    Parameters
    ----------

    ioDevice : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QRemoteObjectNode holds it for as long as
      it lives. None is passed on as no object.
    """
    #  void QRemoteObjectNode::addClientSideConnection(QIODevice *ioDevice)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode23addClientSideConnectionEP9QIODevice',
        self._keptAddressOf(ioDevice),
    )

  def _hostsItself(self, name: str) -> bool:
    """Says whether a source of that name is one of this node, which hosts
    none: see 'QRemoteObjectHostBase'. Written by hand on 2026-12-23 (the
    ledger's P247)."""
    return False

  @overload(str)
  def acquireDynamic(
      self,
      name: str,
  ) -> Optional[QRemoteObjectDynamicReplica]:
    """
    Calls Qt's 'QRemoteObjectDynamicReplica
    *QRemoteObjectNode::acquireDynamic(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#acquireDynamic

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QRemoteObjectDynamicReplica]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectDynamicReplica *QRemoteObjectNode::acquireDynamic(const
    #      QString &name)
    if self._hostsItself(name):
      #  Qt reads the class of the replica then, which is not known yet: by
      #  hand on 2026-12-23 (the ledger's P247).
      infoSpec = """%r hosts %r itself, and Qt has a dynamic replica of a
      source of another node alone."""
      raise RuntimeError(' '.join((infoSpec % (self, name)).split()))
    address = self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode14acquireDynamicERK7QString', name,
    )
    from . import QRemoteObjectDynamicReplica
    return QRemoteObjectDynamicReplica._cuteAt(address)

  @overload(str)
  @overload(str, QtRemoteObjects.InitialAction)
  @overload(str, QtRemoteObjects.InitialAction, QList[int])
  def acquireModel(
      self,
      name: str,
      action: QtRemoteObjects.InitialAction = (
          QtRemoteObjects.InitialAction.FetchRootSize),
      rolesHint: Optional[QList[int]] = None,
  ) -> Optional[QAbstractItemModelReplica]:
    """
    Calls Qt's 'QAbstractItemModelReplica
    *QRemoteObjectNode::acquireModel(const QString &name,
    QtRemoteObjects::InitialAction action, const QList<int> &rolesHint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#acquireModel

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    action : QtRemoteObjects.InitialAction
      Passed on as its number. May be left out, as in Qt: it is then
      QtRemoteObjects.InitialAction.FetchRootSize.

    rolesHint : Optional[QList[int]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[int]()' is then passed on.

    Returns
    -------

    Optional[QAbstractItemModelReplica]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModelReplica *QRemoteObjectNode::acquireModel(const
    #      QString &name, QtRemoteObjects::InitialAction action, const
    #      QList<int> &rolesHint)
    if rolesHint is None:
      rolesHint = QList[int]()
    address = self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode12acquireModelERK7QStringN15QtRemoteOb'
        'jects13InitialActionERK5QListIiE',
        name, action.value, self._valueOf(rolesHint),
    )
    from . import QAbstractItemModelReplica
    return QAbstractItemModelReplica._cuteAt(address)

  @overload()
  @overload(int)
  def waitForRegistry(self, timeout: int = 30000) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectNode::waitForRegistry(int timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#waitForRegistry

    Parameters
    ----------

    timeout : int
      Passed on as it is. May be left out, as in Qt: it is then 30000.
    """
    #  bool QRemoteObjectNode::waitForRegistry(int timeout)
    return self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode15waitForRegistryEi', timeout,
    )

  @overload(QUrl)
  def registryUrlChanged(self, registryUrl: QUrl) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::registryUrlChanged(const QUrl
    &registryUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#registryUrlChanged

    Parameters
    ----------

    registryUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QRemoteObjectNode::registryUrlChanged(const QUrl &registryUrl)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode18registryUrlChangedERK4QUrl',
        self._valueOf(registryUrl),
    )

  @overload(QRemoteObjectAbstractPersistedStore)
  @overload(NoneType)
  def persistedStoreChanged(
      self,
      persistedStore: Optional[QRemoteObjectAbstractPersistedStore],
  ) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::persistedStoreChanged(
    QRemoteObjectAbstractPersistedStore *persistedStore)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#persistedStoreChanged

    Parameters
    ----------

    persistedStore : Optional[QRemoteObjectAbstractPersistedStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectNode::persistedStoreChanged(
    #      QRemoteObjectAbstractPersistedStore *persistedStore)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode21persistedStoreChangedEP35QRemoteObje'
        'ctAbstractPersistedStore',
        self._addressOf(persistedStore),
    )

  @overload(ErrorCode)
  def error(self, errorCode: ErrorCode) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::error(QRemoteObjectNode::ErrorCode
    errorCode)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#error

    Parameters
    ----------

    errorCode : ErrorCode
      Passed on as its number.
    """
    #  void QRemoteObjectNode::error(QRemoteObjectNode::ErrorCode errorCode)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode5errorENS_9ErrorCodeE', errorCode.value,
    )

  @overload(int)
  def heartbeatIntervalChanged(self, heartbeatInterval: int) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::heartbeatIntervalChanged(int
    heartbeatInterval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#heartbeatIntervalChanged

    Parameters
    ----------

    heartbeatInterval : int
      Passed on as it is.
    """
    #  void QRemoteObjectNode::heartbeatIntervalChanged(int
    #      heartbeatInterval)
    self.uglySide.call(
        'ritual_ZN17QRemoteObjectNode24heartbeatIntervalChangedEi',
        heartbeatInterval,
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, a0: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::timerEvent(QTimerEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectnode.html#timerEvent

    Parameters
    ----------

    a0 : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
    self._needEvent(a0)
    ritual = 'ritual_ZN17QRemoteObjectNode10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRemoteObjectNode10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @staticmethod
  def acquire(*__, **_) -> Never:
    """
    Qt's 'template <class ObjectType> ObjectType
    *QRemoteObjectNode::acquire(const QString &name = QString())': a function
    template whose whole body is 'new ObjectType(this, name)', for a replica
    class repc writes from a '.rep' file. That constructor is private in
    every such class, and QRemoteObjectNode is its friend, so a ritual
    calling Qt's public 'acquire<T>(name)' reaches it within Qt's public API.
    The hand version, taken out on 2026-12-08, called the private constructor
    itself. What is missing is the class T: Python has no class repc wrote.
    'acquireDynamic(name)' gives a replica of any source by its name, and
    'acquireModel(name)' one of a model. The road: for each replica class,
    the C++ repc writes of it in a ritual file, with a ritual calling
    'node->acquire<T>(name)', and a cute class of it; then 'acquire(name,
    ReplicaClass)', the class after the value as C++ writes it in angle
    brackets.
    """
    raise NotImplementedError(
        "'QRemoteObjectNode.acquire' has no cute function yet. Qt's "
        "'template <class ObjectType> ObjectType "
        "*QRemoteObjectNode::acquire(const QString &name = QString())': a "
        "function template whose whole body is 'new ObjectType(this, "
        "name)', for a replica class repc writes from a '.rep' file. That "
        "constructor is private in every such class, and QRemoteObjectNode "
        "is its friend, so a ritual calling Qt's public 'acquire<T>(name)' "
        "reaches it within Qt's public API. The hand version, taken out on "
        "2026-12-08, called the private constructor itself. What is missing "
        "is the class T: Python has no class repc wrote. "
        "'acquireDynamic(name)' gives a replica of any source by its name, "
        "and 'acquireModel(name)' one of a model. The road: for each "
        "replica class, the C++ repc writes of it in a ritual file, with a "
        "ritual calling 'node->acquire<T>(name)', and a cute class of it; "
        "then 'acquire(name, ReplicaClass)', the class after the value as "
        "C++ writes it in angle brackets.")

  def registerExternalSchema(self, schema: str, handler: Callable) -> None:
    """
    Gives the node a function to call for a URL of a schema of its own, as
    Qt's 'void QRemoteObjectNode::registerExternalSchema(const QString
    &schema, RemoteObjectSchemaHandler handler)' does: where the node is to
    connect to a URL of that schema, as by 'connectToNode', Qt calls the
    handler with the URL in the place of opening a connection itself, and
    the handler makes it, as with 'addClientSideConnection'. Written by
    hand, on the ritual 'ritual_cute_register_external_schema', written by
    hand, as Qt takes a function of C++ for the handler.

    Qt keeps the handler under the schema until the node goes or another
    handler of the same schema takes its place, and Python holds it
    exactly as long. What the handler raises is raised where Python was,
    by 'Rituals.keepException'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#registerExternalSchema

    Parameters
    ----------

    schema : str
      Passed on as it is: a QString is made of it for the call. The schema
      as 'QUrl.scheme' gives it, without the colon.

    handler : Callable
      Any callable of Python taking one argument, a new cute QUrl, Python's
      own, holding the URL; what it gives is not used.

    Raises
    ------

    TypeException
      'schema' is no str, or 'handler' cannot be called. Nothing reaches
      C++ then.

    TypeError
      The handler cannot be called with the one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  void QRemoteObjectNode::registerExternalSchema(const QString &schema,
    #      RemoteObjectSchemaHandler handler)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from worktoy.waitaminute import TypeException
    from ..QtCore import QUrl
    if not isinstance(schema, str):
      raise TypeException('schema', schema, str)
    QRemoteObjectNode._refuseHandler(
        'handler', handler, 1, 'a handler it can call with the QUrl')
    self._keepForRemoting(
        'ritual_cute_register_external_schema', handler, None,
        (None, ctypes.c_void_p),
        lambda address: (QUrl._cuteOwning(address),), schema)

  @staticmethod
  def _madeSourceLocation(location: Any) -> int:
    """
    Gives the address of a new C++ QRemoteObjectSourceLocation, Qt's
    QPair<QString, QRemoteObjectSourceLocationInfo>, made of the tuple
    (name, info) Python stands it for, on the ritual
    'ritual_cute_ro_source_location_make', written by hand on 2026-12-12.
    The caller removes it with 'ritual_cute_ro_source_location_drop'. Each
    function of QRemoteObjectNode and of QRemoteObjectRegistry taking a
    QRemoteObjectSourceLocation hands it on so.

    Parameters
    ----------

    location : Any
      A tuple or a list of two: the name of the source, a str, and its
      QRemoteObjectSourceLocationInfo, which Qt copies.

    Raises
    ------

    TypeException
      'location' is no tuple or list, its name no str, or its info no
      QRemoteObjectSourceLocationInfo.

    TypeError
      'location' holds other than two things.
    """
    from worktoy.waitaminute import TypeException
    from . import QRemoteObjectSourceLocationInfo
    if not isinstance(location, (tuple, list)):
      raise TypeException('location', location, tuple, list)
    if len(location) != 2:
      infoSpec = """A QRemoteObjectSourceLocation is a pair, a tuple (name,
      info) of two things; the one given holds %d."""
      raise TypeError(' '.join((infoSpec % len(location)).split()))
    name, info = location
    if not isinstance(name, str):
      raise TypeException('name', name, str)
    if not isinstance(info, QRemoteObjectSourceLocationInfo):
      raise TypeException('info', info, QRemoteObjectSourceLocationInfo)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_cute_ro_source_location_make', name,
        CuteMixin._valueOf(info))

  def remoteObjectAdded(self, location: Tuple[str, Any]) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::remoteObjectAdded(const
    QRemoteObjectSourceLocation &a0)', the function emitting the signal of
    that name, as 'node.remoteObjectAdded.emit(location)' calls it. Written
    by hand on 2026-12-12: Qt's QRemoteObjectSourceLocation, a
    QPair<QString, QRemoteObjectSourceLocationInfo>, is a tuple (name, info)
    in Python, made into the pair Qt takes for the call alone; see
    '_madeSourceLocation'.

    A function connected to the signal gets the tuple (name, info), the
    info a copy of its own, read by the rituals
    'ritual_cute_ro_source_location_name' and
    'ritual_cute_ro_source_location_info' (written by hand on 2026-12-12, in
    the ritual file of QRemoteObjectNode); see 'Signal._makeLocationReader'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#remoteObjectAdded

    Parameters
    ----------

    location : Tuple[str, QRemoteObjectSourceLocationInfo]
      The name of the source and where it is, Qt's pair as a tuple. Any
      other value is refused before C++; see '_madeSourceLocation'.
    """
    address = QRemoteObjectNode._madeSourceLocation(location)
    try:
      #  void QRemoteObjectNode::remoteObjectAdded(const
      #      QRemoteObjectSourceLocation &a0)
      self.uglySide.call(
          'ritual_ZN17QRemoteObjectNode17remoteObjectAddedERKSt4pairI7QStri'
          'ng31QRemoteObjectSourceLocationInfoE',
          address,
      )
    finally:
      Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_drop', address)

  def remoteObjectRemoved(self, location: Tuple[str, Any]) -> None:
    """
    Calls Qt's 'void QRemoteObjectNode::remoteObjectRemoved(const
    QRemoteObjectSourceLocation &a0)', the function emitting the signal of
    that name, as 'node.remoteObjectRemoved.emit(location)' calls it.
    Written by hand on 2026-12-12, as 'remoteObjectAdded'. A function
    connected to the signal gets the tuple (name, info); see
    'Signal._makeLocationReader'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnode.html#remoteObjectRemoved

    Parameters
    ----------

    location : Tuple[str, QRemoteObjectSourceLocationInfo]
      The name of the source and where it was, Qt's pair as a tuple. Any
      other value is refused before C++; see '_madeSourceLocation'.
    """
    address = QRemoteObjectNode._madeSourceLocation(location)
    try:
      #  void QRemoteObjectNode::remoteObjectRemoved(const
      #      QRemoteObjectSourceLocation &a0)
      self.uglySide.call(
          'ritual_ZN17QRemoteObjectNode19remoteObjectRemovedERKSt4pairI7QSt'
          'ring31QRemoteObjectSourceLocationInfoE',
          address,
      )
    finally:
      Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_drop', address)
