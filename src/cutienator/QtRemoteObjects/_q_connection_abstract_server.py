"""
QConnectionAbstractServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtNetwork import QAbstractSocket

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QUrl
  from . import QtROServerIoDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QConnectionAbstractServer(QObject):
  """
  The cute side of Qt's QConnectionAbstractServer: a plain Python object
  standing in front of one C++ QConnectionAbstractServer.

  It is built on the cute 'QObject', as Qt's QConnectionAbstractServer is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QConnectionAbstractServer that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr',
  'hasPendingConnections', 'nextPendingConnection', 'address', 'listen',
  'serverError', 'close', 'configureNewConnection', 'newConnection'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QConnectionAbstractServer::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QConnectionAbstractServer::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QConnectionAbstractServer::~QConnectionAbstractServer()': the
    destructor: Python never removes a C++ QConnectionAbstractServer.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QConnectionAbstractServer is created by
    'QConnectionAbstractServer(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QConnectionAbstractServer.
  - Qt tells when it has removed the C++ QConnectionAbstractServer. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QConnectionAbstractServer::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qconnectionabstractserver.html#tr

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
    #  QString QConnectionAbstractServer::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN25QConnectionAbstractServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QConnectionAbstractServer'
  #  The signals Qt declares in QConnectionAbstractServer, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('newConnection',)

  #  A C++ QConnectionAbstractServer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QConnectionAbstractServer'

  #  The functions Qt calls itself that QConnectionAbstractServer is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'hasPendingConnections': (
          ('_ZNK25QConnectionAbstractServer21hasPendingConnectionsEv',
           ('bool', 'number', ''),
           ()),
      ),
      'address': (
          ('_ZNK25QConnectionAbstractServer7addressEv',
           ('address', 'value', 'QtCore:QUrl'),
           ()),
      ),
      'listen': (
          ('_ZN25QConnectionAbstractServer6listenERK4QUrl',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'serverError': (
          ('_ZNK25QConnectionAbstractServer11serverErrorEv',
           ('int', 'enum', 'QtNetwork:QAbstractSocket.SocketError'),
           ()),
      ),
      'close': (
          ('_ZN25QConnectionAbstractServer5closeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'configureNewConnection': (
          ('_ZN25QConnectionAbstractServer22configureNewConnectionEv',
           ('address', 'address', 'QtRemoteObjects:QtROServerIoDevice'),
           ()),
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
    Calls Qt's 'const QMetaObject *QConnectionAbstractServer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QConnectionAbstractServer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QConnectionAbstractServer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def hasPendingConnections(self) -> bool:
    """
    Qt's 'bool QConnectionAbstractServer::hasPendingConnections() const', an
    abstract method: a class built on QConnectionAbstractServer writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().hasPendingConnections()': Qt has
      no 'hasPendingConnections' of its own to run.
    """
    #  bool QConnectionAbstractServer::hasPendingConnections() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no
      'hasPendingConnections' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QConnectionAbstractServer21hasPendingConnectionsEv',
    )

  @AbstractCute
  def address(self) -> QUrl:
    """
    Qt's 'QUrl QConnectionAbstractServer::address() const', an abstract
    method: a class built on QConnectionAbstractServer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#address

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().address()': Qt has no 'address'
      of its own to run.
    """
    #  QUrl QConnectionAbstractServer::address() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no 'address' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QConnectionAbstractServer7addressEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @AbstractCute
  def serverError(self) -> QAbstractSocket.SocketError:
    """
    Qt's 'QAbstractSocket::SocketError
    QConnectionAbstractServer::serverError() const', an abstract method: a
    class built on QConnectionAbstractServer writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#serverError

    Returns
    -------

    QAbstractSocket.SocketError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAbstractSocket.SocketError(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().serverError()': Qt has no
      'serverError' of its own to run.
    """
    #  QAbstractSocket::SocketError QConnectionAbstractServer::serverError()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no 'serverError' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QAbstractSocket.SocketError(self.uglySide.call(
        'ritual_ZNK25QConnectionAbstractServer11serverErrorEv',
    ))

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QConnectionAbstractServer::QConnectionAbstractServer(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QConnectionAbstractServer::QConnectionAbstractServer(QObject *parent)
    self._noteCreation(QConnectionAbstractServer, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN25QConnectionAbstractServerC1EP7QObject',
        self._addressOf(parent),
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

  def nextPendingConnection(self) -> Optional[QtROServerIoDevice]:
    """
    Calls Qt's 'QtROServerIoDevice
    *QConnectionAbstractServer::nextPendingConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html

    Returns
    -------

    Optional[QtROServerIoDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROServerIoDevice *QConnectionAbstractServer::nextPendingConnection()
    address = self.uglySide.call(
        'ritual_ZN25QConnectionAbstractServer21nextPendingConnectionEv',
    )
    from . import QtROServerIoDevice
    return QtROServerIoDevice._cuteAt(address)

  @overload(QUrl)
  @AbstractCute
  def listen(self, address: QUrl) -> bool:
    """
    Qt's 'bool QConnectionAbstractServer::listen(const QUrl &address)', an
    abstract method: a class built on QConnectionAbstractServer writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#listen

    Parameters
    ----------

    address : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().listen(address)': Qt has no
      'listen' of its own to run.
    """
    #  bool QConnectionAbstractServer::listen(const QUrl &address)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no 'listen' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QConnectionAbstractServer6listenERK4QUrl',
        self._valueOf(address),
    )

  @AbstractCute
  def close(self) -> None:
    """
    Qt's 'void QConnectionAbstractServer::close()', an abstract method: a
    class built on QConnectionAbstractServer writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#close

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().close()': Qt has no 'close' of
      its own to run.
    """
    #  void QConnectionAbstractServer::close()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no 'close' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN25QConnectionAbstractServer5closeEv')

  @AbstractCute
  def configureNewConnection(self) -> Optional[QtROServerIoDevice]:
    """
    Qt's 'QtROServerIoDevice
    *QConnectionAbstractServer::configureNewConnection()', an abstract
    method: a class built on QConnectionAbstractServer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html

    Returns
    -------

    Optional[QtROServerIoDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QConnectionAbstractServer, as 'super().configureNewConnection()': Qt
      has no 'configureNewConnection' of its own to run.
    """
    #  QtROServerIoDevice
    #      *QConnectionAbstractServer::configureNewConnection()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QConnectionAbstractServer has no
      'configureNewConnection' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN25QConnectionAbstractServer22configureNewConnectionEv',
    )
    from . import QtROServerIoDevice
    return QtROServerIoDevice._cuteAt(address)

  def newConnection(self) -> None:
    """
    Calls Qt's 'void QConnectionAbstractServer::newConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qconnectionabstractserver.html#newConnection
    """
    #  void QConnectionAbstractServer::newConnection()
    self.uglySide.call(
        'ritual_ZN25QConnectionAbstractServer13newConnectionEv',
    )
