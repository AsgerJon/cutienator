"""
QRestAccessManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qrestaccessmanager.h, Qt 6.12.0. Changes made here are lost,
#  save '_sendCalling', 'deleteResource', 'head', 'get', 'post', 'put',
#  'patch', 'sendCustomRequest', '__doc__', written by hand on 2026-12-22,
#  and '__init__', '_requestSide', '__manager_ugly__',
#  'networkAccessManager', written by hand on 2026-12-22, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals, Ugly
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QByteArray, QIODevice, QJsonDocument, QMetaObject
  from ..QtCore import QVariant
  from . import QHttpMultiPart, QNetworkAccessManager, QNetworkReply
  from . import QNetworkRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QHttpMultiPart = WAIT['QHttpMultiPart']
  QIODevice = WAIT['QIODevice']
  QJsonDocument = WAIT['QJsonDocument']
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkRequest = WAIT['QNetworkRequest']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRestAccessManager(QObject):
  """
  The cute side of Qt's QRestAccessManager: a plain Python object standing in
  front of one C++ QRestAccessManager.

  It is built on the cute 'QObject', as Qt's QRestAccessManager is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRestAccessManager that has a ritual and that Python
  can call so far, 10 names in all: 'metaObject', 'tr',
  'networkAccessManager', 'deleteResource', 'head', 'get', 'post', 'put',
  'patch', 'sendCustomRequest'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRestAccessManager::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QRestAccessManager::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QRestAccessManager::~QRestAccessManager()': the destructor: Python
    never removes a C++ QRestAccessManager.

  What has no ritual
  ------------------

  52 of the 82 functions Qt declares: 27 not a gap; 23 a template; 2
  forbidden. The 23 templates are the requests that take a function; they are
  written by hand and need no ritual, see '_sendCalling'.

  What to expect
  --------------

  - The C++ QRestAccessManager is created by 'QRestAccessManager(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRestAccessManager.
  - Qt tells when it has removed the C++ QRestAccessManager. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Every request, and 'networkAccessManager', raises 'RuntimeError' once Qt
    has removed the QNetworkAccessManager this object was made with.
  - Every request takes, after what it sends, an object and a function Qt
    calls with the QRestReply once the reply is there, as in C++:
    'rest.get(request, context, lambda reply: print(reply.readText()))'.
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
    Calls Qt's 'QString QRestAccessManager::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#tr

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
    #  QString QRestAccessManager::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN18QRestAccessManager2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRestAccessManager'

  #  A C++ QRestAccessManager Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRestAccessManager'

  #  Fallback Variables

  #  Private Variables
  #  The Ugly of the QNetworkAccessManager this object was made with, or None
  #  where it was made with none; see '_requestSide'.
  __manager_ugly__ = None  # type: Optional[Ugly]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QRestAccessManager::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRestAccessManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QRestAccessManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def networkAccessManager(self) -> Optional[QNetworkAccessManager]:
    """
    Calls Qt's 'QNetworkAccessManager
    *QRestAccessManager::networkAccessManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#networkAccessManager

    Returns
    -------

    Optional[QNetworkAccessManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkAccessManager *QRestAccessManager::networkAccessManager()
    #      const
    address = self._requestSide().call(
        'ritual_ZNK18QRestAccessManager20networkAccessManagerEv',
    )
    from . import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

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

  @overload(QNetworkAccessManager)
  @overload(NoneType)
  @overload(QNetworkAccessManager, QObject)
  @overload(QNetworkAccessManager, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      manager: Optional[QNetworkAccessManager],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QRestAccessManager::QRestAccessManager(QNetworkAccessManager
    *manager, QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#QRestAccessManager

    Parameters
    ----------

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRestAccessManager::QRestAccessManager(QNetworkAccessManager *manager,
    #      QObject *parent)
    self._noteCreation(QRestAccessManager, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN18QRestAccessManagerC1EP21QNetworkAccessManagerP7QObject',
        self._addressOf(manager), self._addressOf(parent),
    ))
    if manager is not None:
      self.__manager_ugly__ = manager.uglySide

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _requestSide(self) -> Ugly:
    """
    Gives 'uglySide', for a function that goes on to the
    QNetworkAccessManager this object was made with. Qt keeps its bare
    address, and reads it after it was removed, which ends the program. By
    hand on 2026-12-22 (the ledger's P217).

    Raises
    ------

    RuntimeError
      Qt has removed the QNetworkAccessManager.
    """
    manager = self.__manager_ugly__
    if manager is not None and manager.isGone():
      infoSpec = """Qt has removed the QNetworkAccessManager this '%s' was
      made with, and nothing can be sent without it: make a new one with
      another."""
      info = infoSpec % type(self).__name__
      raise RuntimeError(' '.join(info.split()))
    return self.uglySide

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

  def _sendCalling(
      self,
      context: Optional[QObject],
      callback: Callable,
      send: Callable,
      *given: Any,
  ) -> Optional[QNetworkReply]:
    """
    Sends a request and has a function called once with the reply, as Qt's
    templates taking a 'const ContextTypeForFunctor<Functor> *context' and a
    'Functor &&callback' do. Written by hand, for all of them: the request
    goes as without a function, and the function is connected to the signal
    'finished' of its reply, as Qt does.

    Qt calls the function from a loop of events, with a QRestReply of
    Python's own; not at all where it has removed the object, this
    QRestAccessManager or the reply by then. Python holds the function until
    it is called, or until one of these is removed. What it raises is raised
    where Python was, by 'Rituals.keepException'.

    Parameters
    ----------

    context : Optional[QObject]
      The object the function goes with, or None for none. A function of its
      class, read through the class as C++ writes '&Receiver::slot', is
      called on it.

    callback : Callable
      The function, called with the QRestReply, or with nothing where it
      takes nothing.

    send : Callable
      The request without a function, as 'QRestAccessManager.get': read
      through this class, as a class of a program may write its own 'get'.

    *given : Any
      What the request takes.

    Returns
    -------

    Optional[QNetworkReply]
      What the request gives. None where there is no QNetworkAccessManager:
      the function is never called then.

    Raises
    ------

    ValueError
      The object lives in another thread than this QRestAccessManager, which
      Qt forbids. Nothing is sent then.
    """
    from ..cute import Signal
    from ..QtCore import Qt
    from . import QRestReply
    if context is not None and QObject.thread(context) is not (
        QRestAccessManager.thread(self)):
      infoSpec = """Qt's QRestAccessManager calls a function in its own
      thread, and the object given for '%s' lives in another one."""
      info = infoSpec % (getattr(callback, '__name__', callback),)
      raise ValueError(' '.join(info.split()))
    function = CuteMixin._boundTo(context, callback)
    count = Signal._countTaken(function, 1)
    reply = send(self, *given)
    if reply is None:
      return None

    def finished() -> None:
      """Hands the function the reply."""
      if not self.uglySide.isGone():
        function(*(QRestReply(reply),)[:count])

    CuteMixin._connectIn(
        reply.finished, self if context is None else context, finished,
        Qt.ConnectionType.SingleShotConnection)
    return reply

  @overload(QNetworkRequest)
  def deleteResource(
      self,
      request: QNetworkRequest,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::deleteResource(const
    QNetworkRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#deleteResource

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::deleteResource(const
    #      QNetworkRequest &request)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager14deleteResourceERK15QNetworkRequest',
        self._valueOf(request),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QObject, Callable)
  @overload(QNetworkRequest, NoneType, Callable)
  def deleteResource(
      self,
      request: QNetworkRequest,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::deleteResource(const
    QNetworkRequest &request, const ContextTypeForFunctor<Functor> *context,
    Functor &&callback)'. Written by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#deleteResource

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.deleteResource, request)

  @overload(QNetworkRequest)
  def head(self, request: QNetworkRequest) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::head(const QNetworkRequest
    &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#head

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::head(const QNetworkRequest
    #      &request)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4headERK15QNetworkRequest',
        self._valueOf(request),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QObject, Callable)
  @overload(QNetworkRequest, NoneType, Callable)
  def head(
      self,
      request: QNetworkRequest,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::head(const QNetworkRequest
    &request, const ContextTypeForFunctor<Functor> *context, Functor
    &&callback)'. Written by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#head

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.head, request)

  @overload(QNetworkRequest)
  def get(self, request: QNetworkRequest) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::get(const QNetworkRequest &request)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3getERK15QNetworkRequest',
        self._valueOf(request),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QObject, Callable)
  @overload(QNetworkRequest, NoneType, Callable)
  def get(
      self,
      request: QNetworkRequest,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request, const ContextTypeForFunctor<Functor> *context, Functor
    &&callback)'. Written by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.get, request)

  @overload(QNetworkRequest, QByteArray)
  def get(
      self,
      request: QNetworkRequest,
      data: QByteArray,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request, const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::get(const QNetworkRequest &request,
    #      const QByteArray &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3getERK15QNetworkRequestRK10QByteArra'
        'y',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QJsonDocument)
  def get(
      self,
      request: QNetworkRequest,
      data: QJsonDocument,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request, const QJsonDocument &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::get(const QNetworkRequest &request,
    #      const QJsonDocument &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3getERK15QNetworkRequestRK13QJsonDocu'
        'ment',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QIODevice)
  @overload(QNetworkRequest, NoneType)
  def get(
      self,
      request: QNetworkRequest,
      data: Optional[QIODevice],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request, QIODevice *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::get(const QNetworkRequest &request,
    #      QIODevice *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3getERK15QNetworkRequestP9QIODevice',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, Callable)
  @overload(QNetworkRequest, QJsonDocument, QObject, Callable)
  @overload(QNetworkRequest, QJsonDocument, NoneType, Callable)
  @overload(QNetworkRequest, QIODevice, QObject, Callable)
  @overload(QNetworkRequest, QIODevice, NoneType, Callable)
  @overload(QNetworkRequest, NoneType, QObject, Callable)
  @overload(QNetworkRequest, NoneType, NoneType, Callable)
  def get(
      self,
      request: QNetworkRequest,
      data: Any,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::get(const QNetworkRequest
    &request, DATA data, const ContextTypeForFunctor<Functor> *context,
    Functor &&callback)', a template Qt has for each type of 'data'. Written
    by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#get

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    data : Any
      What is sent, as in the form without a function that takes it: a
      QByteArray, QJsonDocument or QIODevice, or None.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.get, request, data)

  @overload(QNetworkRequest, QJsonDocument)
  def post(
      self,
      request: QNetworkRequest,
      data: QJsonDocument,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, const QJsonDocument &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    #      &request, const QJsonDocument &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4postERK15QNetworkRequestRK13QJsonDoc'
        'ument',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QMap[str, QVariant])
  def post(
      self,
      request: QNetworkRequest,
      data: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, const QVariantMap &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    #      &request, const QVariantMap &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4postERK15QNetworkRequestRK4QMapI7QSt'
        'ring8QVariantE',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray)
  def post(
      self,
      request: QNetworkRequest,
      data: QByteArray,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    #      &request, const QByteArray &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4postERK15QNetworkRequestRK10QByteArr'
        'ay',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QHttpMultiPart)
  def post(
      self,
      request: QNetworkRequest,
      data: QHttpMultiPart,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, QHttpMultiPart *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QHttpMultiPart
      Passed on as the address of its C++ object. None goes to the form
      taking a QIODevice: Qt reads the parts without a look.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    #      &request, QHttpMultiPart *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4postERK15QNetworkRequestP14QHttpMult'
        'iPart',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QIODevice)
  @overload(QNetworkRequest, NoneType)
  def post(
      self,
      request: QNetworkRequest,
      data: Optional[QIODevice],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, QIODevice *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    #      &request, QIODevice *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager4postERK15QNetworkRequestP9QIODevice',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QJsonDocument, QObject, Callable)
  @overload(QNetworkRequest, QJsonDocument, NoneType, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], QObject, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, Callable)
  @overload(QNetworkRequest, QHttpMultiPart, QObject, Callable)
  @overload(QNetworkRequest, QHttpMultiPart, NoneType, Callable)
  @overload(QNetworkRequest, QIODevice, QObject, Callable)
  @overload(QNetworkRequest, QIODevice, NoneType, Callable)
  @overload(QNetworkRequest, NoneType, QObject, Callable)
  @overload(QNetworkRequest, NoneType, NoneType, Callable)
  def post(
      self,
      request: QNetworkRequest,
      data: Any,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::post(const QNetworkRequest
    &request, DATA data, const ContextTypeForFunctor<Functor> *context,
    Functor &&callback)', a template Qt has for each type of 'data'. Written
    by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#post

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    data : Any
      What is sent, as in the form without a function that takes it: a
      QJsonDocument, QMap[str, QVariant], QByteArray, QHttpMultiPart or
      QIODevice, or None.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.post, request, data)

  @overload(QNetworkRequest, QJsonDocument)
  def put(
      self,
      request: QNetworkRequest,
      data: QJsonDocument,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, const QJsonDocument &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::put(const QNetworkRequest &request,
    #      const QJsonDocument &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3putERK15QNetworkRequestRK13QJsonDocu'
        'ment',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QMap[str, QVariant])
  def put(
      self,
      request: QNetworkRequest,
      data: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, const QVariantMap &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::put(const QNetworkRequest &request,
    #      const QVariantMap &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3putERK15QNetworkRequestRK4QMapI7QStr'
        'ing8QVariantE',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray)
  def put(
      self,
      request: QNetworkRequest,
      data: QByteArray,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::put(const QNetworkRequest &request,
    #      const QByteArray &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3putERK15QNetworkRequestRK10QByteArra'
        'y',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QHttpMultiPart)
  def put(
      self,
      request: QNetworkRequest,
      data: QHttpMultiPart,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, QHttpMultiPart *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QHttpMultiPart
      Passed on as the address of its C++ object. None goes to the form
      taking a QIODevice: Qt reads the parts without a look.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::put(const QNetworkRequest &request,
    #      QHttpMultiPart *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3putERK15QNetworkRequestP14QHttpMulti'
        'Part',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QIODevice)
  @overload(QNetworkRequest, NoneType)
  def put(
      self,
      request: QNetworkRequest,
      data: Optional[QIODevice],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, QIODevice *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::put(const QNetworkRequest &request,
    #      QIODevice *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager3putERK15QNetworkRequestP9QIODevice',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QJsonDocument, QObject, Callable)
  @overload(QNetworkRequest, QJsonDocument, NoneType, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], QObject, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, Callable)
  @overload(QNetworkRequest, QHttpMultiPart, QObject, Callable)
  @overload(QNetworkRequest, QHttpMultiPart, NoneType, Callable)
  @overload(QNetworkRequest, QIODevice, QObject, Callable)
  @overload(QNetworkRequest, QIODevice, NoneType, Callable)
  @overload(QNetworkRequest, NoneType, QObject, Callable)
  @overload(QNetworkRequest, NoneType, NoneType, Callable)
  def put(
      self,
      request: QNetworkRequest,
      data: Any,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::put(const QNetworkRequest
    &request, DATA data, const ContextTypeForFunctor<Functor> *context,
    Functor &&callback)', a template Qt has for each type of 'data'. Written
    by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#put

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    data : Any
      What is sent, as in the form without a function that takes it: a
      QJsonDocument, QMap[str, QVariant], QByteArray, QHttpMultiPart or
      QIODevice, or None.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.put, request, data)

  @overload(QNetworkRequest, QJsonDocument)
  def patch(
      self,
      request: QNetworkRequest,
      data: QJsonDocument,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::patch(const
    QNetworkRequest &request, const QJsonDocument &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#patch

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::patch(const QNetworkRequest
    #      &request, const QJsonDocument &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager5patchERK15QNetworkRequestRK13QJsonDo'
        'cument',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QMap[str, QVariant])
  def patch(
      self,
      request: QNetworkRequest,
      data: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::patch(const
    QNetworkRequest &request, const QVariantMap &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#patch

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::patch(const QNetworkRequest
    #      &request, const QVariantMap &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager5patchERK15QNetworkRequestRK4QMapI7QS'
        'tring8QVariantE',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray)
  def patch(
      self,
      request: QNetworkRequest,
      data: QByteArray,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::patch(const
    QNetworkRequest &request, const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#patch

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::patch(const QNetworkRequest
    #      &request, const QByteArray &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager5patchERK15QNetworkRequestRK10QByteAr'
        'ray',
        self._valueOf(request), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QIODevice)
  @overload(QNetworkRequest, NoneType)
  def patch(
      self,
      request: QNetworkRequest,
      data: Optional[QIODevice],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::patch(const
    QNetworkRequest &request, QIODevice *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrestaccessmanager.html#patch

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::patch(const QNetworkRequest
    #      &request, QIODevice *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager5patchERK15QNetworkRequestP9QIODevice',
        self._valueOf(request), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QJsonDocument, QObject, Callable)
  @overload(QNetworkRequest, QJsonDocument, NoneType, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], QObject, Callable)
  @overload(QNetworkRequest, QMap[str, QVariant], NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, Callable)
  @overload(QNetworkRequest, QIODevice, QObject, Callable)
  @overload(QNetworkRequest, QIODevice, NoneType, Callable)
  @overload(QNetworkRequest, NoneType, QObject, Callable)
  @overload(QNetworkRequest, NoneType, NoneType, Callable)
  def patch(
      self,
      request: QNetworkRequest,
      data: Any,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::patch(const
    QNetworkRequest &request, DATA data, const ContextTypeForFunctor<Functor>
    *context, Functor &&callback)', a template Qt has for each type of
    'data'. Written by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#patch

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    data : Any
      What is sent, as in the form without a function that takes it: a
      QJsonDocument, QMap[str, QVariant], QByteArray or QIODevice, or None.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.patch, request, data)

  @overload(QNetworkRequest, QByteArray, QByteArray)
  def sendCustomRequest(
      self,
      request: QNetworkRequest,
      method: QByteArray,
      data: QByteArray,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::sendCustomRequest(const
    QNetworkRequest &request, const QByteArray &method, const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#sendCustomRequest

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    method : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::sendCustomRequest(const
    #      QNetworkRequest &request, const QByteArray &method, const
    #      QByteArray &data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager17sendCustomRequestERK15QNetworkReque'
        'stRK10QByteArrayS5_',
        self._valueOf(request), self._valueOf(method), self._valueOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray, QIODevice)
  @overload(QNetworkRequest, QByteArray, NoneType)
  def sendCustomRequest(
      self,
      request: QNetworkRequest,
      method: QByteArray,
      data: Optional[QIODevice],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::sendCustomRequest(const
    QNetworkRequest &request, const QByteArray &method, QIODevice *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#sendCustomRequest

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    method : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::sendCustomRequest(const
    #      QNetworkRequest &request, const QByteArray &method, QIODevice
    #      *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager17sendCustomRequestERK15QNetworkReque'
        'stRK10QByteArrayP9QIODevice',
        self._valueOf(request), self._valueOf(method), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray, QHttpMultiPart)
  def sendCustomRequest(
      self,
      request: QNetworkRequest,
      method: QByteArray,
      data: Optional[QHttpMultiPart],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::sendCustomRequest(const
    QNetworkRequest &request, const QByteArray &method, QHttpMultiPart
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#sendCustomRequest

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    method : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    data : Optional[QHttpMultiPart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QRestAccessManager::sendCustomRequest(const
    #      QNetworkRequest &request, const QByteArray &method, QHttpMultiPart
    #      *data)
    address = self._requestSide().call(
        'ritual_ZN18QRestAccessManager17sendCustomRequestERK15QNetworkReque'
        'stRK10QByteArrayP14QHttpMultiPart',
        self._valueOf(request), self._valueOf(method), self._addressOf(data),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray, QByteArray, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, QByteArray, NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, QIODevice, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, QIODevice, NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, QHttpMultiPart, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, QHttpMultiPart, NoneType, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, QObject, Callable)
  @overload(QNetworkRequest, QByteArray, NoneType, NoneType, Callable)
  def sendCustomRequest(
      self,
      request: QNetworkRequest,
      method: QByteArray,
      data: Any,
      context: Optional[QObject],
      callback: Callable,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QRestAccessManager::sendCustomRequest(const
    QNetworkRequest &request, const QByteArray &method, DATA data, const
    ContextTypeForFunctor<Functor> *context, Functor &&callback)', a template
    Qt has for each type of 'data'. Written by hand; see '_sendCalling'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrestaccessmanager.html#sendCustomRequest

    Parameters
    ----------

    request : QNetworkRequest
      As in the form without a function.

    method : QByteArray
      As in the form without a function.

    data : Any
      What is sent, as in the form without a function that takes it: a
      QByteArray, QIODevice or QHttpMultiPart, or None.

    context : Optional[QObject]
      The object the function goes with, or None.

    callback : Callable
      The function, called with a QRestReply, or with nothing where it takes
      nothing.

    Returns
    -------

    Optional[QNetworkReply]
      What the form without a function gives.
    """
    return self._sendCalling(
        context, callback, QRestAccessManager.sendCustomRequest, request,
        method, data)
