"""
QtROServerFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
#  lost, save 'registerType', '_findServerCreator', written by hand on
#  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from ..QtCore import QObject, QUrl
  from . import QConnectionAbstractServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtROServerFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtROServerFactory: a plain Python object standing in
  front of one C++ QtROServerFactory.

  C++ hands a QtROServerFactory around as a copy, so every C++
  QtROServerFactory behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtROServerFactory that has a ritual and that Python
  can call so far, 4 names in all: 'instance', 'create', 'isValid',
  'registerType'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtROServerFactory::~QtROServerFactory()': the destructor: Python
    removes its C++ QtROServerFactory by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 leans on 'vtable for TcpServerImpl',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken. Its template, 'registerType', has a ritual written by
  hand.

  What to expect
  --------------

  - The C++ QtROServerFactory is created at the first use, not by
    'QtROServerFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtROServerFactory back gives a copy the ritual made
    for Python, in a new cute QtROServerFactory.
  - Qt's template choosing a type at the call, 'registerType', is written by
    hand: the type is an argument, after the id, as
    'registerType<MyServer>(id)' is 'registerType(id, MyServer)'. Qt then
    makes a server for an address of that scheme by calling the class with
    the parent, as C++'s 'new MyServer(parent)'. The class is held as long
    as the program runs: Qt never says that it lets go of it. What making
    the server raises is raised where Python was.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QtROServerFactory]:
    """
    Calls Qt's 'QtROServerFactory *QtROServerFactory::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#instance

    Returns
    -------

    Optional[QtROServerFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROServerFactory *QtROServerFactory::instance()
    address = Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROServerFactory8instanceEv',
    )
    return QtROServerFactory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROServerFactory'

  #  Qt's '~QtROServerFactory()'. Naming it makes this a value class: Python
  #  owns every C++ QtROServerFactory behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QtROServerFactoryD1Ev'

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

  def __copy__(self) -> QtROServerFactory:
    """
    Gives a new QtROServerFactory made by Qt's copy constructor: a C++
    QtROServerFactory of its own, which Python owns, holding what this one
    holds.
    """
    return QtROServerFactory(self)

  def __deepcopy__(self, memo: dict) -> QtROServerFactory:
    """As '__copy__': C++ copies a QtROServerFactory whole."""
    return QtROServerFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QtROServerFactory) -> None:
    """
    Notes what was given, for Qt's
    'QtROServerFactory::QtROServerFactory(const QtROServerFactory &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroserverfactory.html#QtROServerFactory

    Parameters
    ----------

    other : QtROServerFactory
      Passed on as a value: Qt reads the C++ QtROServerFactory, which stays
      Python's own.
    """
    #  QtROServerFactory::QtROServerFactory(const QtROServerFactory &other)
    self._noteCreation(QtROServerFactory, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROServerFactoryC1ERKS_',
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

  @overload(QUrl)
  @overload(QUrl, QObject)
  @overload(QUrl, NoneType)
  def create(
      self,
      url: QUrl,
      parent: Optional[QObject] = None,
  ) -> Optional[QConnectionAbstractServer]:
    """
    Calls Qt's 'QConnectionAbstractServer *QtROServerFactory::create(const
    QUrl &url, QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#create

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QConnectionAbstractServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QConnectionAbstractServer *QtROServerFactory::create(const QUrl &url,
    #      QObject *parent)
    address = self.uglySide.call(
        'ritual_ZN17QtROServerFactory6createERK4QUrlP7QObject',
        self._valueOf(url), self._addressOf(parent, 'QObject'),
    )
    from . import QConnectionAbstractServer
    return QConnectionAbstractServer._cuteAt(address)

  @overload(QUrl)
  def isValid(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QtROServerFactory::isValid(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#isValid

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QtROServerFactory::isValid(const QUrl &url)
    return self.uglySide.call(
        'ritual_ZN17QtROServerFactory7isValidERK4QUrl', self._valueOf(url),
    )

  @overload(str, type)
  def registerType(self, id: str, cls: type) -> None:
    """
    Has the factory make servers of a class for the addresses of a scheme,
    as Qt's template 'void QtROServerFactory::registerType<T>(const QString
    &id)': 'registerType<MyServer>(id)' is 'registerType(id, MyServer)'.
    Written by hand, on a ritual written by hand.

    Qt keeps, under the id, a function making a 'T' with the parent it is
    handed, 'new T(parent)'. Here that function calls the class,
    'cls(parent)', when Qt asks for a server, as 'create' and
    QRemoteObjectHost do for an address whose scheme is the id. Qt takes
    the server made over. What making it raises is raised where Python
    was, by 'Rituals.keepException', and Qt is given no server.

    Qt never says that it lets go of the function: the factory, and every
    copy of it, holds it under the id until another class is registered
    there. So the class is held as long as the program runs.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroserverfactory.html#registerType

    Parameters
    ----------

    id : str
      The scheme of the addresses, as 'tcp' is that of 'tcp://host:1'.

    cls : type
      The class of the servers: one built on QConnectionAbstractServer
      that writes every abstract method of it and is made from a parent,
      a QObject or None.

    Raises
    ------

    TypeError
      'cls' is no class built on QConnectionAbstractServer, or leaves an
      abstract method unwritten ('MissingImplementation'): the C++
      compiler refuses both.
    """
    import ctypes
    from worktoy.waitaminute.meta import MissingImplementation
    from . import QConnectionAbstractServer
    if not issubclass(cls, QConnectionAbstractServer):
      infoSpec = """Qt's 'QtROServerFactory::registerType' takes a class
      built on QConnectionAbstractServer, not '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    #  Qt's abstract methods of QConnectionAbstractServer: the C++
    #  compiler makes no 'new T(parent)' of a class leaving one unwritten.
    #  worktoy's '__missing_implementations__' misses one written under
    #  '@overload', as 'listen', so each is asked by its name.
    order = cls.__mro__[:cls.__mro__.index(QConnectionAbstractServer)]
    unwritten = [name for name in (
        'hasPendingConnections', 'address', 'listen', 'serverError',
        'close', 'configureNewConnection') if not any(
        CuteMixin._wroteItself(one, name) for one in order)]
    if unwritten:
      raise MissingImplementation(cls, *unwritten)
    call = QtROServerFactory._findServerCreator(cls)
    #  m_creatorFuncs[id] = [](QObject *parent) { return new T(parent); };
    self.uglySide.call(
        'ritual_cute_register_server_type', id,
        ctypes.cast(call, ctypes.c_void_p).value)

  @staticmethod
  def _findServerCreator(cls: type) -> Any:
    """Gives the function of C that makes a server of the class for Qt,
    as 'registerType' hands it over: called with the address of the
    parent, it gives that of a new 'cls(parent)', which Qt takes over, or
    none where making it raised, the exception kept by
    'Rituals.keepException'. One for each class, made at the first asking
    and held on QtROServerFactory as long as the program runs, as Qt
    holds its address. Written by hand."""
    import ctypes
    held = vars(QtROServerFactory).get('__server_creators__', None)
    if held is None:
      held = dict()
      type.__setattr__(QtROServerFactory, '__server_creators__', held)
    if cls in held:
      return held[cls]

    def create(parent: Optional[int]) -> Optional[int]:
      """Called by Qt, as the function 'registerType<T>' keeps."""
      if Rituals.hasKeptException():
        return None
      try:
        from ..QtCore import QObject
        made = cls(QObject._cuteAt(parent))
        return CuteMixin._addressOf(made, 'QConnectionAbstractServer')
      except BaseException as exception:
        Rituals.keepException(exception)
        return None

    shape = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p)
    held[cls] = shape(create)
    return held[cls]
