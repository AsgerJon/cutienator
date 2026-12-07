"""
QHttpServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/qhttpserver.h, Qt 6.12.0. Changes made here are lost, save
#  '_createCallableObject', '_findSpecials', 'addAfterRequestHandler',
#  'createRouteHandler', 'responseImpl', 'route', 'routeImpl',
#  'sendResponse', 'setMissingHandler', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QtPrivate
from . import QAbstractHttpServer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QHttpServerPrivate, QHttpServerRequest, QHttpServerResponder
  from . import QHttpServerRouter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpServerRequest = WAIT['QHttpServerRequest']
  QHttpServerResponder = WAIT['QHttpServerResponder']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServer(QAbstractHttpServer):
  """
  The cute side of Qt's QHttpServer: a plain Python object standing in front
  of one C++ QHttpServer.

  It is built on the cute 'QAbstractHttpServer', as Qt's QHttpServer is built
  on Qt's QAbstractHttpServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpServer that has a ritual and that Python can
  call so far, 10 names in all: 'metaObject', 'tr', 'd_func', 'router',
  'clearMissingHandler', 'setMissingHandlerImpl',
  'addAfterRequestHandlerImpl', 'handleRequest', 'missingHandler',
  'sendResponse'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHttpServer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QHttpServer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QHttpServerPrivate *QHttpServer::d_func() const': takes in
    Python what 'QHttpServerPrivate *QHttpServer::d_func()' takes.
  - Qt's 'QHttpServer::~QHttpServer()': the destructor: Python never removes
    a C++ QHttpServer.
  - Qt's 'const QHttpServerRouter *QHttpServer::router() const': takes in
    Python what 'QHttpServerRouter *QHttpServer::router()' takes.
  - Qt's 'void QHttpServer::sendResponse(QFuture<QHttpServerResponse>
    &&response, const QHttpServerRequest &request, QHttpServerResponder
    &&responder)': takes a type Python has no way to hand over yet:
    cutienator has no cute QFuture.

  What has no ritual
  ------------------

  12 of the 29 functions Qt declares: 10 a template; 2 not a gap.

  What to expect
  --------------

  - The C++ QHttpServer is created at the first use, not by
    'QHttpServer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServer.
  - Qt tells when it has removed the C++ QHttpServer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'sendResponse' taking a QHttpServerResponse is written by hand,
    on the ritual of Qt's function: C++ hands the response and the
    responder over as values moved in ('&&'), which Python cannot copy,
    and Qt's function moves nothing out of them, so both cute objects keep
    standing for their C++ objects, as 'server.sendResponse(response,
    request, responder)'. What C++ makes a response of unasked, as text,
    is taken too. Its form taking a QFuture is not written.
  - Qt's templates taking a handler, 'route', 'setMissingHandler' and
    'addAfterRequestHandler', are written by hand, in Python on the cute
    functions of this class, of QHttpServerRouter and of
    QHttpServerRouterRule: any callable of Python is taken, as
    "server.route('/page/<arg>', page)". The types C++ reads off the
    declaration of a route handler are the classes its parameters are
    annotated with, as 'def page(number: int, request: QHttpServerRequest)
    -> str'; a parameter saying no class is refused with 'TypeError', as
    C++ refuses 'auto'. The class of the rule, which C++ writes in angle
    brackets, comes after the handler. Python holds a handler exactly as
    long as Qt keeps it, and holds no context, as C++ holds its address;
    what a handler raises is raised where Python was.
  - Qt's templates 'routeImpl', 'createRouteHandler' and 'responseImpl',
    the inner steps of 'route', are written by hand the same way: the
    class of the rule and the classes of the parameters of the handler,
    which C++ writes in angle brackets as 'Rule' and 'ViewTraits', come
    after the values, as 'server.createRouteHandler(server, page, (int,
    QHttpServerRequest))'. What a handler gives is made into the
    QHttpServerResponse Qt sends; one giving a QFuture cannot be written
    yet, as cutienator has no cute QFuture.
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
    Calls Qt's 'QString QHttpServer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#tr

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
    #  QString QHttpServer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN11QHttpServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QHttpServer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHttpServer::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QHttpServer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(QObject, NoneType)
  @overload(NoneType, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(NoneType, NoneType)
  def setMissingHandlerImpl(
      self,
      context: Optional[QObject],
      handler: Optional[QtPrivate.QSlotObjectBase],
  ) -> None:
    """
    Calls Qt's 'void QHttpServer::setMissingHandlerImpl(const QObject
    *context, QtPrivate::QSlotObjectBase *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#setMissingHandlerImpl

    Parameters
    ----------

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    handler : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpServer::setMissingHandlerImpl(const QObject *context,
    #      QtPrivate::QSlotObjectBase *handler)
    self.uglySide.call(
        'ritual_ZN11QHttpServer21setMissingHandlerImplEPK7QObjectPN9QtPriva'
        'te15QSlotObjectBaseE',
        self._addressOf(context, 'QObject'), self._addressOf(handler,
        'QtPrivate::QSlotObjectBase'),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QHttpServer::QHttpServer(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#QHttpServer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QHttpServer::QHttpServer(QObject *parent)
    self._noteCreation(QHttpServer, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN11QHttpServerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QHttpServerPrivate]:
    """
    Calls Qt's 'QHttpServerPrivate *QHttpServer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#d_func

    Returns
    -------

    Optional[QHttpServerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpServerPrivate *QHttpServer::d_func()
    address = self.uglySide.call('ritual_ZN11QHttpServer6d_funcEv')
    from . import QHttpServerPrivate
    return QHttpServerPrivate._cuteAt(address)

  def router(self) -> Optional[QHttpServerRouter]:
    """
    Calls Qt's 'QHttpServerRouter *QHttpServer::router()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#router

    Returns
    -------

    Optional[QHttpServerRouter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpServerRouter *QHttpServer::router()
    address = self.uglySide.call('ritual_ZN11QHttpServer6routerEv')
    from . import QHttpServerRouter
    return QHttpServerRouter._cuteAt(address)

  def clearMissingHandler(self) -> None:
    """
    Calls Qt's 'void QHttpServer::clearMissingHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#clearMissingHandler
    """
    #  void QHttpServer::clearMissingHandler()
    self.uglySide.call('ritual_ZN11QHttpServer19clearMissingHandlerEv')

  @overload(QObject, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(QObject, NoneType)
  @overload(NoneType, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(NoneType, NoneType)
  def addAfterRequestHandlerImpl(
      self,
      context: Optional[QObject],
      handler: Optional[QtPrivate.QSlotObjectBase],
  ) -> None:
    """
    Calls Qt's 'void QHttpServer::addAfterRequestHandlerImpl(const QObject
    *context, QtPrivate::QSlotObjectBase *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#addAfterRequestHandlerImpl

    Parameters
    ----------

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    handler : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpServer::addAfterRequestHandlerImpl(const QObject *context,
    #      QtPrivate::QSlotObjectBase *handler)
    self.uglySide.call(
        'ritual_ZN11QHttpServer26addAfterRequestHandlerImplEPK7QObjectPN9Qt'
        'Private15QSlotObjectBaseE',
        self._addressOf(context, 'QObject'), self._addressOf(handler,
        'QtPrivate::QSlotObjectBase'),
    )

  @overload(QHttpServerRequest, QHttpServerResponder)
  def handleRequest(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> bool:
    """
    Calls Qt's 'bool QHttpServer::handleRequest(const QHttpServerRequest
    &request, QHttpServerResponder &responder)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#handleRequest

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QHttpServer::handleRequest(const QHttpServerRequest &request,
    #      QHttpServerResponder &responder)
    return self.uglySide.call(
        'ritual_ZN11QHttpServer13handleRequestERK18QHttpServerRequestR20QHt'
        'tpServerResponder',
        self._valueOf(request), self._addressOf(responder),
    )

  @overload(QHttpServerRequest, QHttpServerResponder)
  def missingHandler(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> None:
    """
    Calls Qt's 'void QHttpServer::missingHandler(const QHttpServerRequest
    &request, QHttpServerResponder &responder)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#missingHandler

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHttpServer::missingHandler(const QHttpServerRequest &request,
    #      QHttpServerResponder &responder)
    self.uglySide.call(
        'ritual_ZN11QHttpServer14missingHandlerERK18QHttpServerRequestR20QH'
        'ttpServerResponder',
        self._valueOf(request), self._addressOf(responder),
    )

  @overload(QObject, object)
  def addAfterRequestHandler(
      self,
      context: QObject,
      handler: Callable,
  ) -> None:
    """
    Adds a handler Qt calls with each response before it is sent, as Qt's
    template 'void QHttpServer::addAfterRequestHandler(const ContextType
    *context, Handler &&handler)' does. Written by hand, as Qt's:
    'addAfterRequestHandlerImpl' with a slot object that calls the
    handler; see '_createCallableObject'.

    Qt calls the handler with the QHttpServerRequest and the
    QHttpServerResponse, which the handler changes in place:

      def stamp(request: QHttpServerRequest,
                response: QHttpServerResponse) -> None:
        headers = response.headers()
        headers.append('X-Stamp', 'cute')
        response.setHeaders(headers)

      server.addAfterRequestHandler(server, stamp)

    The request is a copy Python owns. The response is Qt's own, good
    until the handler returns. A handler taking the request alone, or
    nothing, is called so. Qt calls the handlers in the order they were
    added, for every route whose handler gives a response and for none
    whose handler takes the responder itself.

    Python holds the handler as long as Qt keeps it, which is until Qt
    removes the server; Qt calls it while the context lives. What it
    raises is raised where Python was, by 'Rituals.keepException'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#addAfterRequestHandler

    Parameters
    ----------

    context : QObject
      The object the handler goes with. Qt calls the handler while it
      lives, and takes no handler, with a warning, where it lives in
      another thread than the server; the handler is then let go at once.

    handler : Callable
      Any callable of Python. A function of the class of the context,
      read through the class as C++ writes '&Receiver::slot', is called
      on the context.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      What the C++ compiler refuses: a handler that cannot be called
      with the request and the response, or with the first of them.
      Nothing reaches C++ then.
    """
    #  Asked first: a server or a context Qt has removed raises here,
    #  before a slot object is made that Qt would never take.
    self.uglySide.getAddress()
    context.uglySide.getAddress()
    slot = QHttpServer._createCallableObject(
        context, handler, ('request', 'response'))
    try:
      self.addAfterRequestHandlerImpl(context, slot)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      slot.destroyIfLastRef()
      raise

  @staticmethod
  def _createCallableObject(
      context: Optional[QObject],
      handler: Callable,
      shapes: Tuple[str, ...],
  ) -> QtPrivate.QSlotObjectBase:
    """
    Gives a new slot object of Qt that calls a function of Python, as Qt's
    'QtPrivate::makeCallableObject<Prototype>(handler)' gives one that
    calls a functor of C++. Written by hand, for 'setMissingHandler',
    'addAfterRequestHandler' and 'routeImpl', on no ritual of its own: the
    slot object is a QSlotObjectBase of Qt around one function of C, which
    'ctypes' makes of a function of Python, once for all of them.

    'shapes' says the prototype, what Qt hands the slot object in order,
    and so what the handler is handed:

    - 'match': a copy of Qt's QRegularExpressionMatch, which Python owns.
    - 'request': a copy of Qt's QHttpServerRequest, which Python owns.
    - 'response': Qt's own QHttpServerResponse, in place: what the handler
      changes is changed for Qt. It is good until the handler returns.
    - 'responder': the QHttpServerResponder of the request. C++ cannot
      copy one, so Qt's own is moved into a new one for the call. Where
      the handler keeps that one, to answer later, Python owns it from
      then on, and it is removed when Python lets go of it. Where nothing
      keeps it, it is moved back into Qt's own as the handler returns, as
      if a function of C++ had taken it by reference.

    A handler taking fewer arguments is handed the first of them, as Qt
    calls a functor of C++ taking fewer. A function of the class of
    'context', read through the class as C++ writes '&Receiver::slot', or
    read through the context, is called on the context.

    Qt owns the slot object once Qt is handed it, and Python holds the
    handler exactly as long as Qt keeps the slot object: Qt says when it
    removes it. The context is not held: as C++ holds the address of the
    receiver, the slot object holds the address of the context, and finds
    its cute object at each call. Qt calls a handler only while its
    context lives. What the handler raises is kept by
    'Rituals.keepException' and raised where Python was; while an
    exception is kept, no handler is called.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      What the C++ compiler refuses: a handler that cannot be called with
      what Qt hands over, or with the first of it.
    """
    import ctypes
    import inspect
    from collections.abc import Callable
    import weakref
    from worktoy.waitaminute import TypeException
    from ..cute import Signal
    if not callable(handler):
      raise TypeException('handler', handler, Callable)
    name = getattr(handler, '__name__', None)
    member = None
    if context is not None and isinstance(name, str):
      inClass = getattr(type(context), name, None)
      if inClass is not None and (
          inClass is handler
          or getattr(handler, '__self__', None) is context):
        #  A method of the context: read through it here, for what it
        #  takes, and at each call through the cute object of the
        #  address, so that Python holds no context, as C++ holds no
        #  receiver.
        member = name
        handler = getattr(context, name)
    count = Signal._countTaken(handler, len(shapes))
    try:
      signature = inspect.signature(handler)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is handed all
      #  that Qt hands over.
      signature = None
    if signature is not None and Signal._findDispatcher(handler) is None:
      try:
        signature.bind(*shapes[:count])
      except TypeError as typeError:
        infoSpec = """Qt calls the handler with %s, or with the first of
        them, and %r cannot be called so: %s."""
        handed = ', '.join('the %s' % shape for shape in shapes)
        info = infoSpec % (handed, handler, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    moveRitual = 'ritual_ZN20QHttpServerResponderC1EOS_'
    backRitual = 'ritual_ZN20QHttpServerResponderaSEOS_'
    dropRitual = 'ritual_ZN20QHttpServerResponderD1Ev'
    kept = handler if member is None else None
    if member is not None:
      contextClass = type(context)
      contextAddress = context.uglySide.getAddress()
    del handler

    def call(args: int) -> None:
      """Hands the handler what Qt hands the slot object: 'args' is where
      the addresses of it stand, after the place of a return value."""
      from ..QtCore import QRegularExpressionMatch
      from . import QHttpServerRequest, QHttpServerResponder
      size = ctypes.sizeof(ctypes.c_void_p)
      values, moved = [], None
      for index, shape in enumerate(shapes[:count]):
        address = ctypes.c_void_p.from_address(
            args + (index + 1) * size).value
        if shape == 'match':
          copy = Rituals.callFrom(
              'QtCore', 'ritual_ZN23QRegularExpressionMatchC1ERKS_', address)
          values.append(QRegularExpressionMatch._cuteOwning(copy))
        elif shape == 'request':
          copy = Rituals.callFrom(
              'QtHttpServer', 'ritual_ZN18QHttpServerRequestC1ERKS_',
              address)
          values.append(QHttpServerRequest._cuteOwning(copy))
        elif shape == 'response':
          values.append(CuteMixin._cuteOfHanded(
              'address', 'QtHttpServer:QHttpServerResponse', address))
        else:
          heap = Rituals.callFrom('QtHttpServer', moveRitual, address)
          values.append(QHttpServerResponder._cuteAt(heap))
          moved = (address, heap, weakref.ref(values[-1]))
      function = kept
      if function is None:
        function = getattr(contextClass._cuteAt(contextAddress), member)
      try:
        function(*values)
      finally:
        del values[:], function
        if moved is not None:
          own, heap, alive = moved
          responder = alive()
          if responder is None:
            #  Nothing kept the responder: back into Qt's own, which Qt
            #  removes as it always does, and the empty one goes.
            try:
              Rituals.callFrom('QtHttpServer', backRitual, own, heap)
            finally:
              Rituals.callFrom('QtHttpServer', dropRitual, heap)
          else:
            #  Kept, to answer later: Python's own from here on.
            responder.uglySide.setDeleteRitual(dropRitual)

    state = globals().get('__callable_objects__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  what each slot object calls, by the address of the slot object,
      #  and the one function of C all of them have.
      held = dict()

      def run(which: int, this: int, receiver: int, args: int,
              ret: int) -> None:
        """Qt's 'ImplFn' of every slot object made here: called with 0
        to remove the slot object at 'this', with 1 to call it, and with
        2 to compare it."""
        try:
          if which == 1:
            if not Rituals.hasKeptException():
              held[this](args)
          elif which == 0:
            held.pop(this, None)
            Rituals.callFrom(
                'QtCore', 'ritual_ZN9QtPrivate15QSlotObjectBaseD1Ev', this)
          elif which == 2 and ret:
            #  Qt compares slot objects to end a connection by a function
            #  of C++, which none of these is.
            ctypes.c_bool.from_address(ret).value = False
        except BaseException as exception:
          Rituals.keepException(exception)

      implShape = ctypes.CFUNCTYPE(
          None, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p,
          ctypes.c_void_p, ctypes.c_void_p)
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault(
          '__callable_objects__', (held, implShape(run)))
    held, run = state
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate15QSlotObjectBaseC1EPFviPS0_P7QObjectPPvPbE',
        ctypes.cast(run, ctypes.c_void_p).value)
    held[address] = call
    return QtPrivate.QSlotObjectBase._cuteAt(address)

  @staticmethod
  def _findSpecials(viewTraits: Tuple[type, ...]) -> Tuple[type, ...]:
    """
    Gives the QHttpServerRequest and the QHttpServerResponder among the
    classes of the parameters of a handler, in the order the handler
    takes them, which Qt calls its specials, as Qt's 'responseImpl' reads
    them off 'ViewTraits'; and refuses what the static_asserts of that
    template refuse, in Qt's words. Written by hand, for
    'createRouteHandler' and 'responseImpl'.

    Raises
    ------

    TypeException
      'viewTraits' holds something that is no class.

    TypeError
      More than two specials, a special before a piece of the path, or
      two of one class.
    """
    from worktoy.waitaminute import TypeException
    from . import QHttpServerRequest, QHttpServerResponder
    for cls in viewTraits:
      if not isinstance(cls, type):
        raise TypeException('viewTraits', cls, type)
    special = (QHttpServerRequest, QHttpServerResponder)
    found = (*(cls for cls in viewTraits if cls in special),)
    if len(found) > 2:
      raise TypeError('Handlers will accept up to two specials')
    last = (*viewTraits[len(viewTraits) - len(found):],)
    if len(found) == 1 and last != found:
      raise TypeError('Request or responder must be the last argument')
    if len(found) == 2 and last != found:
      raise TypeError('The two specials must be the two last arguments')
    if found == (QHttpServerRequest, QHttpServerRequest):
      raise TypeError('Cannot have multiple request arguments')
    if found == (QHttpServerResponder, QHttpServerResponder):
      raise TypeError('Cannot have multiple responder arguments')
    return found

  @overload(QObject, object, tuple)
  def createRouteHandler(
      self,
      context: QObject,
      viewHandler: Callable,
      viewTraits: Tuple[type, ...],
  ) -> Callable:
    """
    Gives the function a rule calls for a request it takes, made of a
    handler of a route, as Qt's template 'auto
    QHttpServer::createRouteHandler<ViewHandler, ViewTraits>(const
    ContextType *context, ViewHandler &&viewHandler)' does, an inner step
    of 'route'. Written by hand, in Python as Qt's lines: what comes back
    is called with a QRegularExpressionMatch, a QHttpServerRequest and a
    QHttpServerResponder, binds the handler to the pieces of the path by
    'QHttpServerRouterRule.bindCaptured', and answers by 'responseImpl'.

    The classes of the parameters of the handler, which C++ writes as
    'ViewTraits' in angle brackets, come after the values.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#createRouteHandler

    Parameters
    ----------

    context : QObject
      The object a handler that is a function of its class is called on.

    viewHandler : Callable
      The handler of the route. What comes back holds it.

    viewTraits : Tuple[type, ...]
      The class of each parameter of the handler, in order.

    Returns
    -------

    Callable
      The function, taking the match, the request and the responder. It
      holds no cute QHttpServer and no context: as C++ holds their
      addresses, it finds their cute objects by their addresses when
      called, so they are let go as before. A method read through the
      context, as 'context.page', is held as the function of its class,
      as C++ holds '&Receiver::page'.

    Raises
    ------

    TypeError
      What the C++ compiler refuses in 'responseImpl': the request and
      the responder are not the last parameters, or there are more than
      one of either.
    """
    from . import QHttpServerRouterRule
    QHttpServer._findSpecials(viewTraits)
    address = self.uglySide.getAddress()
    contextClass = type(context)
    contextAddress = context.uglySide.getAddress()
    name = getattr(viewHandler, '__name__', None)
    if isinstance(name, str) and getattr(
        viewHandler, '__self__', None) is context:
      inClass = getattr(contextClass, name, None)
      if inClass is not None:
        #  A method read through the context: the function of its class,
        #  called on the context found at each call.
        viewHandler = inClass
    del context

    def routeHandler(match: Any, request: Any, responder: Any) -> None:
      """Answers one request by the handler of the route."""
      boundViewHandler = QHttpServerRouterRule.bindCaptured(
          contextClass._cuteAt(contextAddress), viewHandler, match,
          viewTraits)
      QHttpServer._cuteAt(address).responseImpl(
          boundViewHandler, request, responder, viewTraits)

    return routeHandler

  @overload(object, QHttpServerRequest, QHttpServerResponder, tuple)
  def responseImpl(
      self,
      boundViewHandler: Callable,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
      viewTraits: Tuple[type, ...],
  ) -> None:
    """
    Calls a handler bound to the pieces of a path with the request and
    the responder it takes, and sends what it gives, as Qt's template
    'void QHttpServer::responseImpl<ViewTraits, T>(T &boundViewHandler,
    const QHttpServerRequest &request, QHttpServerResponder &&responder)'
    does, an inner step of 'route'. Written by hand, in Python as Qt's
    lines, on the ritual of Qt's 'sendResponse'.

    The classes of the parameters of the handler, which C++ writes as
    'ViewTraits' in angle brackets, come after the values. By them:

    - A handler taking no responder gives the response: a
      QHttpServerResponse, or what Qt makes one of, text, bytes, a
      QByteArray, a QJsonObject, a QJsonArray or a
      QHttpServerResponder.StatusCode. Qt hands it to the handlers of
      'addAfterRequestHandler' and sends it. A response made here of
      what the handler gave is removed when Python lets go of it.
    - A handler taking the responder answers by it, and gives nothing.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#responseImpl

    Parameters
    ----------

    boundViewHandler : Callable
      Called with the request, the responder, both in the order of
      'viewTraits', or nothing.

    request : QHttpServerRequest
      Handed to the handler as it is, and passed on to Qt as a value.

    responder : QHttpServerResponder
      Handed to the handler as it is, or passed on to Qt, which answers
      by it.

    viewTraits : Tuple[type, ...]
      The class of each parameter of the handler, in order.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: the request and the responder are
      not the last parameters, or there are more than one of either; a
      handler taking no responder gives nothing, or what Qt makes no
      response of; a handler taking the responder gives something. A
      handler giving a QFuture cannot be written yet: cutienator has no
      cute QFuture.
    """
    from . import QHttpServerResponder, QHttpServerResponse
    specials = QHttpServer._findSpecials(viewTraits)
    handed = [responder if cls is QHttpServerResponder else request
              for cls in specials]
    given = boundViewHandler(*handed)
    if QHttpServerResponder in specials:
      if given is not None:
        infoSpec = """Handlers with responder argument must have void
        return type: the handler answers by the responder, and gave a
        '%s'."""
        info = infoSpec % type(given).__name__
        raise TypeError(' '.join(info.split()))
      return
    if given is None:
      infoSpec = """Handlers without responder argument must have return
      value: the handler gave None, and Qt sends what it gives."""
      raise TypeError(' '.join(infoSpec.split()))
    response = given
    if not isinstance(given, QHttpServerResponse):
      infoSpec = """Qt makes the response of what the handler gives: a
      QHttpServerResponse, text, bytes, a QByteArray, a QJsonObject, a
      QJsonArray or a QHttpServerResponder.StatusCode, and the handler
      gave a '%s'."""
      info = ' '.join((infoSpec % type(given).__name__).split())
      if isinstance(given, (int, float)):
        #  Python would make the StatusCode of that value of a whole
        #  number, and C++ makes a response of no number: StatusCode is
        #  an enum class.
        raise TypeError(info)
      try:
        response = QHttpServerResponse(given)
        #  Made here, and nothing in C++ knows of it: Python's own.
        response.uglySide.setDeleteRitual(
            'ritual_ZN19QHttpServerResponseD1Ev')
      except TypeError as typeError:
        raise TypeError(info) from typeError
    #  void QHttpServer::sendResponse(QHttpServerResponse &&response, const
    #      QHttpServerRequest &request, QHttpServerResponder &&responder)
    self.uglySide.call(
        'ritual_ZN11QHttpServer12sendResponseEO19QHttpServerResponseRK18QHt'
        'tpServerRequestO20QHttpServerResponder',
        self._valueOf(response), self._valueOf(request),
        self._valueOf(responder),
    )

  @overload(str, QObject, object)
  @overload(str, QObject, object, type)
  def route(
      self,
      pathPattern: str,
      context: QObject,
      viewHandler: Callable,
      Rule: Optional[type] = None,
  ) -> Any:
    """
    Adds a rule to the router of the server for the requests of every
    method Qt knows, as Qt's template 'Rule *QHttpServer::route<Rule,
    ViewHandler>(const QString &pathPattern, const ContextType *context,
    ViewHandler &&viewHandler)' does. Written by hand, as Qt's: 'routeImpl'
    without a method; see the form taking a method.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#route-1
    """
    from . import QHttpServerRequest, QHttpServerRouterRule
    if Rule is None and callable(context) and isinstance(
        viewHandler, type) and issubclass(
        viewHandler, QHttpServerRouterRule):
      #  A handler that is a QObject, and the class of the rule after it:
      #  'route(pattern, handler, Rule)', with no context given.
      return self.route(
          pathPattern, QHttpServerRequest.Method.AnyKnown, self, context,
          viewHandler)
    if Rule is None:
      Rule = QHttpServerRouterRule
    viewTraits = QHttpServerRouterRule._findViewTraits(context, viewHandler)
    return self.routeImpl(
        pathPattern, context, viewHandler, Rule, viewTraits)

  @overload(str, object, QObject, object)
  @overload(str, object, QObject, object, type)
  def route(
      self,
      pathPattern: str,
      method: Any,
      context: QObject,
      viewHandler: Callable,
      Rule: Optional[type] = None,
  ) -> Any:
    """
    Adds a rule to the router of the server: the requests of a method
    whose path matches a pattern go to a handler, as Qt's template 'Rule
    *QHttpServer::route<Rule, ViewHandler>(const QString &pathPattern,
    QHttpServerRequest::Methods method, const ContextType *context,
    ViewHandler &&viewHandler)' does. Written by hand, as Qt's: 'routeImpl'
    with the classes of the parameters of the handler.

    The handler takes the pieces of the path, one for each '<arg>' of the
    pattern, and after them the QHttpServerRequest, the
    QHttpServerResponder, both or neither:

      def page(number: int, request: QHttpServerRequest) -> str:
        return 'page %d for %s' % (number, request.remoteAddress())

      server.route('/page/<arg>', QHttpServerRequest.Method.Get, server,
                   page)

    C++ reads the types of the parameters off the declaration of the
    handler; Python reads their classes off its annotations, see
    'QHttpServerRouterRule._findViewTraits'. By the class of a parameter
    Qt finds its piece of the path and converts it: int is C++'s 'int',
    float 'double', str 'QString', bytes 'QByteArray', a cute class as
    QUrl its own type, and one of cutienator's sized numbers the number of
    that width and sign; see 'QHttpServerRouter.converters'. A parameter
    that says no class is refused, as C++ refuses 'auto': a lambda taking
    arguments cannot say any, and is no handler.

    A handler taking no responder gives the response: a
    QHttpServerResponse, or what Qt makes one of, as text. One taking the
    responder answers by it and gives nothing; it may keep the responder
    and answer later. The request is a copy Python owns. See
    'responseImpl' and '_createCallableObject'.

    Python holds the handler as long as Qt keeps the rule, which is until
    Qt removes the server; Qt calls it while the context lives. What it
    raises is raised where Python was, by 'Rituals.keepException', and so
    is 'TypeError' for a piece of a path Qt cannot convert to the class
    of its parameter, where C++ hands the handler an empty value.

    The class of the rule, which C++ writes in angle brackets, comes
    after the handler: 'route<MyRule>(pattern, handler)' is
    'route(pattern, handler, MyRule)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#route

    Parameters
    ----------

    pathPattern : str
      The pattern of the path, as '/page/<arg>'.

    method : QHttpServerRequest.Methods
      The methods of the requests the rule takes.

    context : QObject
      The object the rule goes with: Qt calls the handler while it lives.
      A handler that is a function of its class, read through the class
      as C++ writes '&Receiver::page', is called on it.

    viewHandler : Callable
      Any callable of Python whose parameters say their classes.

    Rule : Optional[type]
      The class of the rule made: QHttpServerRouterRule, or a class
      built on it. May be left out, as in Qt: it is then
      QHttpServerRouterRule.

    Returns
    -------

    Optional[Rule]
      The rule, which the router of the server holds. None where Qt
      refuses it: the pattern has an '<arg>' no parameter fills, a
      parameter is of a type the router has no converter for, the methods
      are none Qt knows, or the context lives in another thread than the
      server.

    Raises
    ------

    TypeException
      'method' is no QHttpServerRequest.Methods.

    TypeError
      What the C++ compiler refuses: a parameter of the handler that says
      no class, or one of a type that cannot be copied; the request and
      the responder not being the last parameters, or more than one of
      either; a 'Rule' that is no class built on QHttpServerRouterRule.
      Nothing reaches C++ then.
    """
    from . import QHttpServerRouterRule
    if Rule is None and callable(context) and isinstance(
        viewHandler, type) and issubclass(
        viewHandler, QHttpServerRouterRule):
      #  A handler that is a QObject, and the class of the rule after it:
      #  'route(pattern, method, handler, Rule)', with no context given.
      return self.route(pathPattern, method, self, context, viewHandler)
    if Rule is None:
      Rule = QHttpServerRouterRule
    viewTraits = QHttpServerRouterRule._findViewTraits(context, viewHandler)
    return self.routeImpl(
        pathPattern, method, context, viewHandler, Rule, viewTraits)

  @overload(str, object)
  @overload(str, object, type)
  def route(
      self,
      pathPattern: str,
      viewHandler: Callable,
      Rule: Optional[type] = None,
  ) -> Any:
    """
    Adds a rule to the router of the server for the requests of every
    method Qt knows, with the server itself as the context, as Qt's
    template 'Rule *QHttpServer::route<Rule, ViewHandler>(const QString
    &pathPattern, ViewHandler &&viewHandler)' does:

      server.route('/', lambda: 'hello world')

    Written by hand, as Qt's: 'route(pathPattern,
    QHttpServerRequest.Method.AnyKnown, self, viewHandler, Rule)'; see
    the form taking a method and a context.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#route-3
    """
    from . import QHttpServerRequest
    if Rule is not None and isinstance(
        viewHandler, QHttpServerRequest.Method):
      #  The methods, and a handler that is a class: 'route(pattern,
      #  method, Handler)', the form taking a method.
      return self.route(pathPattern, viewHandler, self, Rule)
    method = QHttpServerRequest.Method.AnyKnown
    if Rule is None:
      return self.route(pathPattern, method, self, viewHandler)
    return self.route(pathPattern, method, self, viewHandler, Rule)

  @overload(str, object, object)
  @overload(str, object, object, type)
  def route(
      self,
      pathPattern: str,
      method: Any,
      viewHandler: Callable,
      Rule: Optional[type] = None,
  ) -> Any:
    """
    Adds a rule to the router of the server with the server itself as the
    context, as Qt's template 'Rule *QHttpServer::route<Rule,
    ViewHandler>(const QString &pathPattern, QHttpServerRequest::Methods
    method, ViewHandler &&viewHandler)' does. Written by hand, as Qt's:
    'route(pathPattern, method, self, viewHandler, Rule)'; see the form
    taking a context.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#route-2
    """
    if Rule is None:
      return self.route(pathPattern, method, self, viewHandler)
    return self.route(pathPattern, method, self, viewHandler, Rule)

  @overload(str, object, QObject, object, type, tuple)
  def routeImpl(
      self,
      pathPattern: str,
      method: Any,
      context: QObject,
      viewHandler: Callable,
      Rule: type,
      viewTraits: Tuple[type, ...],
  ) -> Any:
    """
    Makes a rule of a class for a pattern, methods and a handler, and
    adds it to the router of the server, as Qt's template 'Rule
    *QHttpServer::routeImpl<Rule, ViewHandler, ViewTraits>(const QString
    &pathPattern, QHttpServerRequest::Methods method, const ContextType
    *context, ViewHandler &&viewHandler)' does, the inner step of 'route'.
    Written by hand, in Python as Qt's lines: 'createRouteHandler', a
    rule of 'Rule' made with a slot object that calls what that gave, see
    '_createCallableObject', and 'addRule' of the router.

    The class of the rule and the classes of the parameters of the
    handler, which C++ writes as 'Rule' and 'ViewTraits' in angle
    brackets, come after the values.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#routeImpl

    Parameters
    ----------

    pathPattern : str
      The pattern of the path, as '/page/<arg>'.

    method : QHttpServerRequest.Methods
      The methods of the requests the rule takes.

    context : QObject
      The object the rule goes with.

    viewHandler : Callable
      The handler of the route.

    Rule : type
      The class of the rule made: QHttpServerRouterRule, or a class
      built on it, made as 'Rule(pathPattern, method, context, slot)'
      with the QtPrivate.QSlotObjectBase Qt calls.

    viewTraits : Tuple[type, ...]
      The class of each parameter of the handler, in order.

    Returns
    -------

    Optional[Rule]
      The rule, which the router of the server holds. None where Qt
      refuses it; see 'route'.

    Raises
    ------

    TypeException
      'method' is no QHttpServerRequest.Methods.

    TypeError
      What the C++ compiler refuses; see 'route'.
    """
    from worktoy.waitaminute import TypeException
    from . import QHttpServerRequest, QHttpServerRouterRule
    if not isinstance(method, QHttpServerRequest.Methods):
      raise TypeException('method', method, QHttpServerRequest.Methods)
    if not issubclass(Rule, QHttpServerRouterRule):
      infoSpec = """Qt makes the rule of a route of QHttpServerRouterRule
      or of a class built on it, and '%s' is neither."""
      raise TypeError(' '.join((infoSpec % Rule.__name__).split()))
    routerHandler = self.createRouteHandler(context, viewHandler, viewTraits)
    #  Asked first, before a slot object is made that Qt would never
    #  take: a parameter Qt reads no type of (Qt's static_assert
    #  "ViewHandler arguments are in the wrong order or not supported"),
    #  and a server or a context Qt has removed, raise here.
    for cls in viewTraits:
      QHttpServerRouterRule._findMetaType(cls)
    router = self.router()
    context.uglySide.getAddress()
    slot = QHttpServer._createCallableObject(
        None, routerHandler, ('match', 'request', 'responder'))
    try:
      #  As Qt's 'std::make_unique<Rule>(pathPattern, method, context,
      #  std::move(routerHandler))'. The C++ rule is made at the second
      #  line, and the slot object is its own from there on.
      rule = Rule(pathPattern, method, context, slot)
      ruleAddress = rule.uglySide.getAddress()
    except BaseException:
      #  No rule was made: Qt took no slot object, and never lets go of
      #  it.
      slot.destroyIfLastRef()
      raise
    try:
      return router.addRule(rule, viewHandler, viewTraits)
    except (NotImplementedError, ValueError):
      #  No ritual here, or more parameters than it takes: raised before
      #  Qt took the rule. The one made above goes, and its slot object
      #  and the handler with it.
      Rituals.callFrom(
          'QtHttpServer', 'ritual_ZN21QHttpServerRouterRuleD1Ev',
          ruleAddress)
      raise

  @overload(str, QObject, object, type, tuple)
  def routeImpl(
      self,
      pathPattern: str,
      context: QObject,
      viewHandler: Callable,
      Rule: type,
      viewTraits: Tuple[type, ...],
  ) -> Any:
    """
    Makes a rule of a class for a pattern and a handler, for the requests
    of every method Qt knows, and adds it to the router of the server, as
    Qt's template 'Rule *QHttpServer::routeImpl<Rule, ViewHandler,
    ViewTraits>(const QString &pathPattern, const ContextType *context,
    ViewHandler &&viewHandler)' does. Written by hand: the method Qt's
    constructor of the rule fills in there,
    QHttpServerRequest.Method.AnyKnown, is filled in here; see the form
    taking a method.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#routeImpl
    """
    from . import QHttpServerRequest
    return self.routeImpl(
        pathPattern, QHttpServerRequest.Method.AnyKnown, context,
        viewHandler, Rule, viewTraits)

  @overload(object, QHttpServerRequest, QHttpServerResponder)
  def sendResponse(
      self,
      response: Any,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> None:
    """
    Sends a response to a request by its responder, after handing it to
    each handler of 'addAfterRequestHandler', as Qt's 'void
    QHttpServer::sendResponse(QHttpServerResponse &&response, const
    QHttpServerRequest &request, QHttpServerResponder &&responder)' does.
    Written by hand, on the ritual of Qt's function:

      def missing(request: QHttpServerRequest,
                  responder: QHttpServerResponder) -> None:
        server.sendResponse('hello', request, responder)

    C++ hands the response and the responder over as values moved in
    ('&&'), and Python cannot copy either: Qt's classes forbid it. Qt's
    function moves nothing out of them, though: it reads both where they
    are, the after request handlers may change the response in place, and
    the responder sends it. So Python hands Qt its own C++ objects, and
    both cute objects keep standing for them, as before the call: a change
    the handlers made is seen in the response, and the responder has
    answered.

    Qt's other form, taking a 'QFuture<QHttpServerResponse>', is not
    written: cutienator has no cute QFuture yet, so Python has no such
    object to hand over.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserver.html#sendResponse

    Parameters
    ----------

    response : Any
      A QHttpServerResponse, passed on as it is; or what C++ makes one of
      unasked, text, bytes, a QByteArray, a QJsonObject, a QJsonArray or a
      QHttpServerResponder.StatusCode, of which a QHttpServerResponse is
      made for the call, as C++ makes one for a value moved in. Text goes
      as its UTF-8, as Qt's form taking a QString sends it, and bytes (or
      a bytearray) as a QByteArray of every byte, a byte 0 among them. A
      response made here is removed when Python lets go of it.

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which
      stays as it was.

    responder : QHttpServerResponder
      The responder of the request, as Qt hands it to a handler. Qt sends
      the response by it.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: a response that is None, a number,
      which C++ makes no response of, as StatusCode is an enum class, or
      anything else Qt makes no QHttpServerResponse of. Nothing reaches
      C++ then.
    """
    from . import QHttpServerResponse
    if not isinstance(response, QHttpServerResponse):
      infoSpec = """Qt takes a QHttpServerResponse, or what C++ makes one
      of: text, bytes, a QByteArray, a QJsonObject, a QJsonArray or a
      QHttpServerResponder.StatusCode, and was given a '%s'."""
      info = ' '.join((infoSpec % type(response).__name__).split())
      if response is None or isinstance(response, (int, float)):
        #  Python would make the StatusCode of that value of a whole
        #  number, and C++ makes a response of no number: StatusCode is
        #  an enum class.
        raise TypeError(info)
      try:
        if isinstance(response, str):
          #  Qt's 'QHttpServerResponse(const QString &data)': the text
          #  as UTF-8 in a QByteArray, a letter 0 kept, as C++ keeps it.
          from ..QtCore import QString
          response = QString(response).toUtf8()
        elif isinstance(response, (bytes, bytearray)):
          #  A QByteArray of every byte, a byte 0 and bytes that are no
          #  UTF-8 among them, as C++ makes the response of one.
          from ..QtCore import QByteArray
          response = QByteArray(bytes(response))
        made = QHttpServerResponse(response)
        #  Made here, and nothing in C++ knows of it: Python's own.
        made.uglySide.setDeleteRitual('ritual_ZN19QHttpServerResponseD1Ev')
      except TypeError as typeError:
        raise TypeError(info) from typeError
      response = made
    #  void QHttpServer::sendResponse(QHttpServerResponse &&response, const
    #      QHttpServerRequest &request, QHttpServerResponder &&responder)
    self.uglySide.call(
        'ritual_ZN11QHttpServer12sendResponseEO19QHttpServerResponseRK18QHt'
        'tpServerRequestO20QHttpServerResponder',
        self._valueOf(response), self._valueOf(request),
        self._valueOf(responder),
    )

  @overload(QObject, object)
  def setMissingHandler(self, context: QObject, handler: Callable) -> None:
    """
    Sets the handler of the requests no route takes, as Qt's template
    'void QHttpServer::setMissingHandler(const ContextType *context,
    Handler &&handler)' does. Written by hand, as Qt's:
    'setMissingHandlerImpl' with a slot object that calls the handler; see
    '_createCallableObject'.

    Qt calls the handler with the QHttpServerRequest and the
    QHttpServerResponder, by which the handler answers:

      def missing(request: QHttpServerRequest,
                  responder: QHttpServerResponder) -> None:
        responder.write(QHttpServerResponder.StatusCode.NotFound)

      server.setMissingHandler(server, missing)

    The request is a copy Python owns. The responder may be kept, to
    answer later. A handler taking the request alone, or nothing, is
    called so.

    Python holds the handler exactly as long as Qt keeps it: until
    'clearMissingHandler', until another handler is set, or until Qt
    removes the server; Qt calls it while the context lives. What it
    raises is raised where Python was, by 'Rituals.keepException'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserver.html#setMissingHandler

    Parameters
    ----------

    context : QObject
      The object the handler goes with. Qt calls the handler while it
      lives, and takes no handler, with a warning, where it lives in
      another thread than the server; the handler is then let go at once,
      and the one set before stays.

    handler : Callable
      Any callable of Python. A function of the class of the context,
      read through the class as C++ writes '&Receiver::slot', is called
      on the context.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      What the C++ compiler refuses: a handler that cannot be called
      with the request and the responder, or with the first of them.
      Nothing reaches C++ then.
    """
    #  Asked first: a server or a context Qt has removed raises here,
    #  before a slot object is made that Qt would never take.
    self.uglySide.getAddress()
    context.uglySide.getAddress()
    slot = QHttpServer._createCallableObject(
        context, handler, ('request', 'responder'))
    try:
      self.setMissingHandlerImpl(context, slot)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      slot.destroyIfLastRef()
      raise
