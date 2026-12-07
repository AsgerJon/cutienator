"""
QRemoteObjectHostBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Changes made here are
#  lost, save '_keepNameFilter', 'proxy', 'reverseProxy', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QRemoteObjectNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from ..QtCore import QAbstractItemModel, QIODevice, QItemSelectionModel
  from ..QtCore import QMetaObject, QUrl
  from . import QRemoteObjectHostBasePrivate, SourceApiMap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QIODevice = WAIT['QIODevice']
  QItemSelectionModel = WAIT['QItemSelectionModel']
  QRemoteObjectHostBasePrivate = WAIT['QRemoteObjectHostBasePrivate']
  QUrl = WAIT['QUrl']
  SourceApiMap = WAIT['SourceApiMap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectHostBase(QRemoteObjectNode):
  """
  The cute side of Qt's QRemoteObjectHostBase: a plain Python object standing
  in front of one C++ QRemoteObjectHostBase.

  It is built on the cute 'QRemoteObjectNode', as Qt's QRemoteObjectHostBase
  is built on Qt's QRemoteObjectNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectHostBase that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'tr', 'setName',
  'enableRemoting', 'disableRemoting', 'addHostSideConnection', 'hostUrl',
  'setHostUrl', 'd_func', 'proxy', 'reverseProxy'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRemoteObjectHostBase::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QRemoteObjectHostBase::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QRemoteObjectHostBase::~QRemoteObjectHostBase()': the destructor:
    Python never removes a C++ QRemoteObjectHostBase.
  - Qt's 'const QRemoteObjectHostBasePrivate *QRemoteObjectHostBase::d_func()
    const': takes in Python what 'QRemoteObjectHostBasePrivate
    *QRemoteObjectHostBase::d_func()' takes.

  What has no ritual
  ------------------

  3 of the 21 functions Qt declares: 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QRemoteObjectHostBase is created at the first use, not by
    'QRemoteObjectHostBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectHostBase.
  - Qt tells when it has removed the C++ QRemoteObjectHostBase. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'proxy' and 'reverseProxy', taking a name filter Qt keeps, are written
    by hand on rituals written by hand: 'host.proxy(registryUrl)',
    'host.proxy(registryUrl, hostUrl, filter)', 'host.reverseProxy()' or
    'host.reverseProxy(filter)', the filter any callable taking the name
    of an object and the name of its type and giving a bool; left out,
    Qt's own filter forwards every object. Python holds a filter as long
    as Qt keeps it, and what it raises is raised where Python was.
  """

  #  The enums Qt writes inside QRemoteObjectHostBase, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class AllowedSchemas(CuteNum):
    """
    The enum 'QRemoteObjectHostBase::AllowedSchemas' of Qt, with the 2 names
    Qt gives in it.
    """

    BuiltInSchemasOnly = Kee[int](0)
    AllowExternalRegistration = Kee[int](1)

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
    Calls Qt's 'QString QRemoteObjectHostBase::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#tr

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
    #  QString QRemoteObjectHostBase::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN21QRemoteObjectHostBase2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectHostBase'

  #  A C++ QRemoteObjectHostBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectHostBase'

  #  The functions Qt calls itself that QRemoteObjectHostBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'hostUrl': (
          ('_ZNK21QRemoteObjectHostBase7hostUrlEv',
           ('address', 'value', 'QtCore:QUrl'),
           ()),
      ),
      'setHostUrl': (
          ('_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSchem'
           'asE',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('int', 'enum',
                'QtRemoteObjects:QRemoteObjectHostBase.AllowedSchemas'),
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
    Calls Qt's 'const QMetaObject *QRemoteObjectHostBase::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRemoteObjectHostBase::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QRemoteObjectHostBase10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def hostUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QRemoteObjectHostBase::hostUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#hostUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QRemoteObjectHostBase::hostUrl() const
    ritual = 'ritual_ZNK21QRemoteObjectHostBase7hostUrlEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QRemoteObjectHostBase7hostUrlEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QRemoteObjectHostBase::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QRemoteObjectHostBase::setName(const QString &name)
    ritual = 'ritual_ZN21QRemoteObjectHostBase7setNameERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QRemoteObjectHostBase7setNameERK7QString'
    self.uglySide.call(ritual, name)

  @overload(QUrl)
  @overload(QUrl, AllowedSchemas)
  def setHostUrl(
      self,
      hostAddress: QUrl,
      allowedSchemas: AllowedSchemas = AllowedSchemas.BuiltInSchemasOnly,
  ) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectHostBase::setHostUrl(const QUrl
    &hostAddress, AllowedSchemas allowedSchemas)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#setHostUrl

    Parameters
    ----------

    hostAddress : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    allowedSchemas : AllowedSchemas
      Passed on as its number. May be left out, as in Qt: it is then
      AllowedSchemas.BuiltInSchemasOnly.
    """
    #  bool QRemoteObjectHostBase::setHostUrl(const QUrl &hostAddress,
    #      AllowedSchemas allowedSchemas)
    ritual = (
        'ritual_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSc'
        'hemasE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14All'
          'owedSchemasE')
    return self.uglySide.call(
        ritual, self._valueOf(hostAddress), allowedSchemas.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _keepNameFilter(
      self,
      ritual: str,
      filter: Callable,
      *args: Any,
  ) -> bool:
    """
    Runs 'ritual_cute_host_proxy' or 'ritual_cute_host_reverse_proxy',
    rituals written by hand, with a name filter of Python, and gives what
    Qt gives. Written by hand, for 'proxy' and 'reverseProxy'.

    Qt asks the filter about each object it may forward, with the name of
    the object and the name of its type, each a str; the filter gives True
    to forward it. A filter giving anything but a bool or an int raises
    'TypeError'. What it raises is raised where Python was, by
    'Rituals.keepException', and Qt is told False. Python holds the filter
    exactly as long as Qt keeps it; see
    'QRemoteObjectNode._keepForRemoting'.

    Raises
    ------

    TypeException
      'filter' cannot be called. Nothing reaches C++ then.

    TypeError
      'filter' cannot be called with the two texts, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    QRemoteObjectNode._refuseHandler(
        'filter', filter, 2,
        'a filter it can call with the name of an object and of its type')

    def filterForQt(name: str, typeName: str) -> bool:
      """Asks the filter of Python about one object, for Qt."""
      taken = filter(name, typeName)
      if not isinstance(taken, int):
        infoSpec = """A name filter of 'proxy' and 'reverseProxy' gives
        a bool, and %r gave %r."""
        info = infoSpec % (filter, taken)
        raise TypeError(' '.join(info.split()))
      return bool(taken)

    return self._keepForRemoting(
        ritual, filterForQt, False,
        (ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p),
        lambda first, second: (
            Rituals.takeText(first), Rituals.takeText(second)),
        *args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRemoteObjectHostBasePrivate, QObject)
  @overload(QRemoteObjectHostBasePrivate, NoneType)
  def __init__(
      self,
      d: QRemoteObjectHostBasePrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectHostBase::QRemoteObjectHostBase(
    QRemoteObjectHostBasePrivate &a0, QObject *a1)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#QRemoteObjectHostBase

    Parameters
    ----------

    d : QRemoteObjectHostBasePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRemoteObjectHostBase::QRemoteObjectHostBase(
    #      QRemoteObjectHostBasePrivate &a0, QObject *a1)
    self._noteCreation(QRemoteObjectHostBase, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN21QRemoteObjectHostBaseC1ER28QRemoteObjectHostBasePrivate'
        'P7QObject',
        self._addressOf(d), self._addressOf(parent, 'QObject'),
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

  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, str)
  @overload(NoneType, str)
  def enableRemoting(
      self,
      object: Optional[QObject],
      name: str = '',
  ) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectHostBase::enableRemoting(QObject *object,
    const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#enableRemoting

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  bool QRemoteObjectHostBase::enableRemoting(QObject *object, const
    #      QString &name)
    return self.uglySide.call(
        'ritual_ZN21QRemoteObjectHostBase14enableRemotingEP7QObjectRK7QStri'
        'ng',
        self._addressOf(object, 'QObject'), name,
    )

  @overload(QAbstractItemModel, str, QList[int])
  @overload(NoneType, str, QList[int])
  @overload(QAbstractItemModel, str, QList[int], QItemSelectionModel)
  @overload(QAbstractItemModel, str, QList[int], NoneType)
  @overload(NoneType, str, QList[int], QItemSelectionModel)
  @overload(NoneType, str, QList[int], NoneType)
  def enableRemoting(
      self,
      model: Optional[QAbstractItemModel],
      name: str,
      roles: QList[int],
      selectionModel: Optional[QItemSelectionModel] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectHostBase::enableRemoting(QAbstractItemModel
    *model, const QString &name, const QList<int> roles, QItemSelectionModel
    *selectionModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#enableRemoting

    Parameters
    ----------

    model : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    selectionModel : Optional[QItemSelectionModel]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QRemoteObjectHostBase::enableRemoting(QAbstractItemModel *model,
    #      const QString &name, const QList<int> roles, QItemSelectionModel
    #      *selectionModel)
    return self.uglySide.call(
        'ritual_ZN21QRemoteObjectHostBase14enableRemotingEP18QAbstractItemM'
        'odelRK7QString5QListIiEP19QItemSelectionModel',
        self._addressOf(model), name, self._valueOf(roles),
        self._addressOf(selectionModel),
    )

  @overload(QObject, SourceApiMap)
  @overload(QObject, NoneType)
  @overload(NoneType, SourceApiMap)
  @overload(NoneType, NoneType)
  @overload(QObject, SourceApiMap, QObject)
  @overload(QObject, SourceApiMap, NoneType)
  @overload(QObject, NoneType, QObject)
  @overload(QObject, NoneType, NoneType)
  @overload(NoneType, SourceApiMap, QObject)
  @overload(NoneType, SourceApiMap, NoneType)
  @overload(NoneType, NoneType, QObject)
  @overload(NoneType, NoneType, NoneType)
  def enableRemoting(
      self,
      object: Optional[QObject],
      api: Optional[SourceApiMap],
      adapter: Optional[QObject] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectHostBase::enableRemoting(QObject *object,
    const SourceApiMap *a1, QObject *adapter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#enableRemoting

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    api : Optional[SourceApiMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    adapter : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QRemoteObjectHostBase::enableRemoting(QObject *object, const
    #      SourceApiMap *a1, QObject *adapter)
    return self.uglySide.call(
        'ritual_ZN21QRemoteObjectHostBase14enableRemotingEP7QObjectPK12Sour'
        'ceApiMapS1_',
        self._addressOf(object, 'QObject'), self._addressOf(api),
        self._addressOf(adapter, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def disableRemoting(self, remoteObject: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectHostBase::disableRemoting(QObject
    *remoteObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#disableRemoting

    Parameters
    ----------

    remoteObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRemoteObjectHostBase::disableRemoting(QObject *remoteObject)
    return self.uglySide.call(
        'ritual_ZN21QRemoteObjectHostBase15disableRemotingEP7QObject',
        self._addressOf(remoteObject, 'QObject'),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def addHostSideConnection(self, ioDevice: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QRemoteObjectHostBase::addHostSideConnection(QIODevice
    *ioDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#addHostSideConnection

    Parameters
    ----------

    ioDevice : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectHostBase::addHostSideConnection(QIODevice *ioDevice)
    self.uglySide.call(
        'ritual_ZN21QRemoteObjectHostBase21addHostSideConnectionEP9QIODevic'
        'e',
        self._addressOf(ioDevice),
    )

  def d_func(self) -> Optional[QRemoteObjectHostBasePrivate]:
    """
    Calls Qt's 'QRemoteObjectHostBasePrivate
    *QRemoteObjectHostBase::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#d_func

    Returns
    -------

    Optional[QRemoteObjectHostBasePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectHostBasePrivate *QRemoteObjectHostBase::d_func()
    address = self.uglySide.call('ritual_ZN21QRemoteObjectHostBase6d_funcEv')
    from . import QRemoteObjectHostBasePrivate
    return QRemoteObjectHostBasePrivate._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, QUrl)
  def proxy(self, registryUrl: QUrl, hostUrl: Optional[QUrl] = None) -> bool:
    """
    Forwards the objects of the nodes of another registry from this node,
    as Qt's 'bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl,
    const QUrl &hostUrl, RemoteObjectNameFilter filter)' does with the
    filter left out, Qt's own filter forwarding every object:
    'host.proxy(registryUrl)' or 'host.proxy(registryUrl, hostUrl)'.
    Written by hand, on the ritual 'ritual_cute_host_proxy', written by
    hand, which runs Qt's own form here, as no filter is given.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#proxy

    Parameters
    ----------

    registryUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    hostUrl : Optional[QUrl]
      As 'registryUrl'. May be left out, as in Qt: it is then an empty
      QUrl, and the node Qt makes inside is no host.

    Returns
    -------

    bool
      What Qt gave back: False where it refused to proxy, as for a URL of
      a schema it does not know or a second proxy.
    """
    #  bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
    #      &hostUrl, RemoteObjectNameFilter filter)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from ..QtCore import QUrl
    if hostUrl is None:
      hostUrl = QUrl()
    return self.uglySide.call(
        'ritual_cute_host_proxy', None, None, None,
        self._valueOf(registryUrl), self._valueOf(hostUrl))

  @overload(QUrl, QUrl, object)
  def proxy(
      self,
      registryUrl: QUrl,
      hostUrl: QUrl,
      filter: Callable,
  ) -> bool:
    """
    Forwards the objects of the nodes of another registry from this node
    that a filter of Python lets through, as Qt's 'bool
    QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
    &hostUrl, RemoteObjectNameFilter filter)' does:
    'host.proxy(registryUrl, hostUrl, filter)'. Written by hand, on the
    ritual 'ritual_cute_host_proxy', written by hand, as Qt takes a
    function of C++ for the filter.

    Qt asks the filter about each object the registry tells of, with the
    name of the object and the name of its type, each a str, and forwards
    the object where it gives True. Qt keeps the filter in its proxy as
    long as the node lives, and Python holds it as long; where Qt refuses
    to proxy, it lets go of it at once. What the filter raises is raised
    where Python was, by 'Rituals.keepException', and the object is not
    forwarded.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjecthostbase.html#proxy

    Parameters
    ----------

    registryUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    hostUrl : QUrl
      As 'registryUrl'. An empty QUrl, 'QUrl()', for a node inside that is
      no host.

    filter : Callable
      Any callable of Python taking two str, the name of an object and
      the name of its type, and giving a bool.

    Returns
    -------

    bool
      What Qt gave back: False where it refused to proxy, as for a URL of
      a schema it does not know or a second proxy.

    Raises
    ------

    TypeException
      'filter' cannot be called, None among them: Qt would call it. Leave
      it out for Qt's own filter. Nothing reaches C++ then.

    TypeError
      'filter' cannot be called with the two texts, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
    #      &hostUrl, RemoteObjectNameFilter filter)
    return self._keepNameFilter(
        'ritual_cute_host_proxy', filter, self._valueOf(registryUrl),
        self._valueOf(hostUrl))

  @overload()
  def reverseProxy(self) -> bool:
    """
    Forwards the objects enabled on the node 'proxy' made inside to the
    registry it proxies, as Qt's 'bool
    QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter filter)'
    does with the filter left out, Qt's own filter forwarding every
    object: 'host.reverseProxy()'. Written by hand, on the ritual
    'ritual_cute_host_reverse_proxy', written by hand, which runs Qt's own
    form here, as no filter is given.

    Qt refuses where 'proxy' has not been called with a host URL first, or
    where this node is no registry.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#reverseProxy

    Returns
    -------

    bool
      What Qt gave back: False where it refused.
    """
    #  bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter
    #      filter)
    return self.uglySide.call(
        'ritual_cute_host_reverse_proxy', None, None, None)

  @overload(object)
  def reverseProxy(self, filter: Callable) -> bool:
    """
    Forwards the objects enabled on the node 'proxy' made inside to the
    registry it proxies that a filter of Python lets through, as Qt's
    'bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter
    filter)' does: 'host.reverseProxy(filter)'. Written by hand, on the
    ritual 'ritual_cute_host_reverse_proxy', written by hand, as Qt takes
    a function of C++ for the filter.

    The filter is asked as for 'proxy', and kept and let go the same way.
    Qt refuses where 'proxy' has not been called with a host URL first, or
    where this node is no registry, and lets go of the filter then.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjecthostbase.html#reverseProxy

    Parameters
    ----------

    filter : Callable
      Any callable of Python taking two str, the name of an object and
      the name of its type, and giving a bool.

    Returns
    -------

    bool
      What Qt gave back: False where it refused.

    Raises
    ------

    TypeException
      'filter' cannot be called, None among them: Qt would call it. Leave
      it out for Qt's own filter. Nothing reaches C++ then.

    TypeError
      'filter' cannot be called with the two texts, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter
    #      filter)
    return self._keepNameFilter(
        'ritual_cute_host_reverse_proxy', filter)
