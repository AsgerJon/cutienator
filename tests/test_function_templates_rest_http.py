"""
TestFunctionTemplatesRestHttp tests the templates of Qt's QHttpServer,
QHttpServerRouter, QHttpServerRouterRule and QAbstractOAuth2 that take a
handler, written by hand on 2026-12-06: any callable of Python is taken,
the types C++ reads off a functor are the classes its parameters are
annotated with, and a type C++ writes in angle brackets is an argument
after the values. They run against the real target files, with real
requests over a socket of this machine. Where a check stands on a ritual
the target files here do not have yet (one written by hand on
2026-12-06), it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest

import gc
import socket
import sys
import threading
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _pump(app: Any, until: Callable, seconds: float = 5.0) -> None:
  """Runs the events of Qt until 'until' says True, or the time is up."""
  end = time.time() + seconds
  while not until() and time.time() < end:
    app.processEvents()
    time.sleep(0.005)


def _ask(app: Any, port: int, path: str, method: str = 'GET') -> bytes:
  """Sends one request to the server at 'port' from a thread, runs the
  events of Qt until the answer is in, and gives the answer. What a
  handler raised is raised here, after the thread is done."""
  got = []  # type: List[bytes]

  def client() -> None:
    """Asks and reads the answer to the end."""
    data = b''
    try:
      with socket.create_connection(('127.0.0.1', port), 5) as connection:
        connection.sendall(
            b'%s %s HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n'
            % (method.encode(), path.encode()))
        while True:
          chunk = connection.recv(4096)
          if not chunk:
            break
          data += chunk
    except OSError as error:
      data += b'<<%s>>' % repr(error).encode()
    got.append(data)

  thread = threading.Thread(target=client)
  thread.start()
  try:
    _pump(app, lambda: bool(got))
  finally:
    #  The socket closes on a timeout of its own where nothing answers.
    while thread.is_alive():
      app.processEvents()
      thread.join(0.01)
  return got[0] if got else b''


class TestFunctionTemplatesRestHttp(BaseTest):
  """Handlers of Python for QHttpServer and QAbstractOAuth2."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _server(self) -> Any:
    """Gives a QHttpServer listening on a free port of this machine, and
    the port."""
    from cutienator.QtHttpServer import QHttpServer
    from cutienator.QtNetwork import QHostAddress, QTcpServer
    server = QHttpServer()
    tcp = QTcpServer()
    local = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
    self.assertTrue(tcp.listen(local, 0))
    self.assertTrue(server.bind(tcp))
    return server, tcp.serverPort()

  @staticmethod
  def _held() -> int:
    """Gives how many handlers of Python Qt keeps right now."""
    import cutienator.QtHttpServer._q_http_server as module
    state = getattr(module, '__callable_functors__', None)
    return 0 if state is None else len(state[0])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServerRouterRule  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_bind_front(self) -> None:
    """Qt's std::bind_front: the arguments given first, then the rest."""
    from cutienator.QtHttpServer import QHttpServerRouterRule as Rule
    self.assertEqual(Rule.bind_front(lambda *a: a, 1, 2)(3), (1, 2, 3))
    self.assertEqual(Rule.bind_front(lambda: 'x')(), 'x')
    with self.assertRaises(TypeError):
      Rule.bind_front(5, 1)

  def test_view_traits(self) -> None:
    """The classes of the parameters of a handler, read off its
    annotations, and what C++ refuses refused."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtHttpServer import QHttpServerRequest
    from cutienator.QtHttpServer import QHttpServerRouterRule as Rule

    def page(number: int, name: str, url: QUrl,
             request: QHttpServerRequest) -> str:
      """A handler of four parameters."""

    self.assertEqual(Rule._findViewTraits(None, page),
                     (int, str, QUrl, QHttpServerRequest))

    class Receiver(QObject):
      """A context whose method is a handler."""

      def slot(self, number: quint32) -> str:
        """A method, read through the class as '&Receiver::slot'."""
        return 'slot %d' % number

    receiver = Receiver()
    self.assertEqual(Rule._findViewTraits(receiver, Receiver.slot),
                     (quint32,))
    self.assertEqual(Rule._findViewTraits(None, receiver.slot), (quint32,))

    def keyword(a: int, *, b: int = 3, **more: Any) -> None:
      """Keywords Qt never hands over are not counted."""

    self.assertEqual(Rule._findViewTraits(None, keyword), (int,))

    def mustName(a: int, *, b: int) -> None:
      """A keyword Qt cannot hand over."""

    for bad in (lambda a: a, lambda *a: a, mustName):
      with self.assertRaises(TypeError):
        Rule._findViewTraits(None, bad)
    with self.assertRaises(TypeError):
      Rule._findViewTraits(None, 5)

  def test_meta_types_of_parameters(self) -> None:
    """The QMetaType Qt finds a piece of a path by, for each class."""
    from cutienator.cute import qint64, quint8, quint32
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder)
    from cutienator.QtHttpServer import QHttpServerRouterRule as Rule
    names = {int: 'int', float: 'double', str: 'QString',
             bytes: 'QByteArray', QUrl: 'QUrl', quint8: 'uchar',
             quint32: 'uint', qint64: 'qlonglong',
             QHttpServerRequest: 'void', QHttpServerResponder: 'void'}
    for cls, name in names.items():
      self.assertEqual(Rule._findMetaType(cls).name(), name)
    with self.assertRaises(TypeError):
      Rule._findMetaType(QObject)
    with self.assertRaises(TypeError):
      Rule._findMetaType(5)

  def test_bind_captured(self) -> None:
    """Each piece of a path made the class of its parameter, the rest
    left for the request and the responder."""
    from cutienator.cute import quint8, quint64
    from cutienator.QtCore import QObject, QRegularExpression, QUrl
    from cutienator.QtHttpServer import QHttpServerRequest
    from cutienator.QtHttpServer import QHttpServerRouterRule as Rule
    match = QRegularExpression(
        '^/user/([+-]?\\d+)/([^/]+)/(.*)$').match('/user/42/bob/a/b')

    def page(number: int, name: str, rest: QUrl,
             request: QHttpServerRequest) -> Any:
      """Gives what it was handed."""
      return number, name, rest.toString(), request

    bound = Rule.bindCaptured(None, page, match)
    self.assertEqual(bound('request'), (42, 'bob', 'a/b', 'request'))
    pair = Rule.bindCaptured(None, lambda a, b: (a, b), match,
                             (quint8, bytes))()
    self.assertEqual(int(pair[0]), 42)
    self.assertIsInstance(pair[0], quint8)
    self.assertEqual(pair[1], b'bob')
    self.assertEqual(Rule.bindCapturedImpl(
        None, lambda a: a, match, (1,), (int, str))(), 'bob')
    big = QRegularExpression('^/(\\d+)$').match('/300')
    with self.assertRaises(OverflowError):
      Rule.bindCapturedImpl(None, lambda a: a, big, (0,), (quint8,))
    for text, fits in (('2147483647', True), ('-2147483648', True),
                       ('2147483648', False), ('-2147483649', False)):
      piece = QRegularExpression('^/(.*)$').match('/' + text)
      if fits:
        self.assertEqual(Rule.bindCapturedImpl(
            None, lambda a: a, piece, (0,), (int,))(), int(text))
      else:
        with self.assertRaises(OverflowError):
          Rule.bindCapturedImpl(None, lambda a: a, piece, (0,), (int,))
    #  Written as a number and too large for the type: OverflowError,
    #  for C++'s 'int', a sized number and C++'s 'double' alike.
    for text, cls in (('99999999999999999999', quint64), ('-1', quint64),
                      ('99999999999999999999', int), ('9' * 400, float)):
      piece = QRegularExpression('^/(.*)$').match('/' + text)
      with self.assertRaises(OverflowError):
        Rule.bindCapturedImpl(None, lambda a: a, piece, (0,), (cls,))
    word = QRegularExpression('^/(.*)$').match('/abc')
    for cls in (int, quint64, float):
      with self.assertRaises(TypeError):
        Rule.bindCapturedImpl(None, lambda a: a, word, (0,), (cls,))

    class Receiver(QObject):
      """A context with a static function and a method."""

      @staticmethod
      def alone(number: int) -> Any:
        """Called without the context, as C++ calls it."""
        return number

      def method(self, number: int) -> Any:
        """Called on the context."""
        return self, number

    receiver = Receiver()
    one = QRegularExpression('^/(\\d+)$').match('/7')
    self.assertEqual(Rule.bindCaptured(receiver, Receiver.alone, one)(), 7)
    self.assertEqual(
        Rule.bindCaptured(receiver, Receiver.method, one)(), (receiver, 7))
    for indexes, traits in (((5,), (int,)), ):
      with self.assertRaises(IndexError):
        Rule.bindCapturedImpl(None, lambda *a: a, match, indexes, traits)
    with self.assertRaises(TypeError):
      Rule.bindCapturedImpl(
          None, lambda *a: a, match, (0,), (QHttpServerRequest,))
    with self.assertRaises(TypeError):
      Rule.bindCapturedImpl(None, lambda *a: a, match, 5, (int,))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServer: the static_asserts of 'responseImpl'  # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_specials_refused(self) -> None:
    """The request and the responder only last, one of each, as Qt's
    static_asserts say, refused before anything reaches C++."""
    from cutienator.QtHttpServer import (QHttpServer, QHttpServerRequest,
                                         QHttpServerResponder)
    Request, Responder = QHttpServerRequest, QHttpServerResponder
    find = QHttpServer._findSpecials
    self.assertEqual(find((int, Request)), (Request,))
    self.assertEqual(find((int, Request, Responder)), (Request, Responder))
    self.assertEqual(find((Responder, Request)), (Responder, Request))
    self.assertEqual(find((int, str)), ())
    for bad in ((Request, int), (Request, Request),
                (Responder, Responder), (Request, Responder, Request),
                (Request, Responder, int)):
      with self.assertRaises(TypeError):
        find(bad)
    server = QHttpServer()
    for bad in (lambda a: a, lambda *a: a, 5):
      with self.assertRaises(TypeError):
        server.route('/x/<arg>', bad)

    def wrong(request: QHttpServerRequest, number: int) -> str:
      """The request before a piece of the path."""

    with self.assertRaises(TypeError):
      server.route('/x/<arg>', wrong)
    with self.assertRaises(TypeError):
      server.route('/x', QHttpServerRequest.Method.Get, server, wrong)
    with self.assertRaises(TypeError):
      server.route('/x', 5, server, lambda: 'x')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServer: real requests  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_route(self) -> None:
    """Rules of handlers of Python answering real requests: a piece of
    the path made an int, the request, the responder, a context, the
    class of the rule given, and what a handler raises raised here."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QObject
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder,
                                         QHttpServerRouterRule)
    S = QHttpServerResponder.StatusCode
    server, port = self._server()
    before = self._held()

    def page(number: int, request: QHttpServerRequest) -> str:
      """Gives text of the number and the path."""
      return 'page %d at %s' % (number, request.url().path())

    rule = self._orSkip(lambda: server.route('/page/<arg>', page))
    self.assertIsInstance(rule, QHttpServerRouterRule)
    self.assertEqual(self._held(), before + 1)
    answer = _ask(self.app, port, '/page/7')
    self.assertIn(b'200 OK', answer.split(b'\r\n')[0])
    self.assertTrue(answer.endswith(b'page 7 at /page/7'))
    self.assertIn(b'404', _ask(self.app, port, '/page/x').split(b'\r\n')[0])

    def answers(name: str, responder: QHttpServerResponder) -> None:
      """Answers by the responder."""
      from cutienator.QtCore import QByteArray
      responder.write(
          QByteArray(name.encode()), QByteArray(b'text/plain'), S.Accepted)

    server.route('/name/<arg>', QHttpServerRequest.Method.Get, server,
                 answers)
    answer = _ask(self.app, port, '/name/bob')
    self.assertIn(b'202', answer.split(b'\r\n')[0])
    self.assertTrue(answer.endswith(b'bob'))
    self.assertIn(b'404', _ask(self.app, port, '/name/bob', 'POST').split(
        b'\r\n')[0])

    class Receiver(QObject):
      """A context whose method is a handler."""

      def size(self, number: quint16) -> str:
        """Gives the sized number."""
        return 'size %d' % number

      def byte(self, number: quint8) -> str:
        """Takes a type the router of Qt has no converter for."""
        return 'byte %d' % number

    receiver = Receiver()
    rule = server.route('/size/<arg>', receiver, Receiver.size,
                        QHttpServerRouterRule)
    self.assertIsInstance(rule, QHttpServerRouterRule)
    self.assertTrue(
        _ask(self.app, port, '/size/60000').endswith(b'size 60000'))
    with self.assertRaises(OverflowError):
      _ask(self.app, port, '/size/70000')
    #  Refused by Qt, as in C++: no converter for 'uchar'.
    self.assertIsNone(server.route('/byte/<arg>', receiver, Receiver.byte))

    def boom() -> str:
      """Raises."""
      raise ZeroDivisionError('in the handler')

    server.route('/boom', boom)
    with self.assertRaises(ZeroDivisionError):
      _ask(self.app, port, '/boom')

    def nothing() -> None:
      """Gives nothing, where Qt wants a response."""

    server.route('/nothing', nothing)
    with self.assertRaises(TypeError):
      _ask(self.app, port, '/nothing')
    #  Refused by Qt: no parameter fills the '<arg>'.
    self.assertIsNone(server.route('/two/<arg>/<arg>', page))

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_route_context_removed(self) -> None:
    """A rule whose context Qt removed takes no request more; Qt keeps
    the rule, and Python the handler, until the server goes."""
    from cutienator.QtCore import QObject
    server, port = self._server()
    context = QObject()
    before = self._held()
    self._orSkip(lambda: server.route('/gone', context, lambda: 'here'))
    self.assertTrue(_ask(self.app, port, '/gone').endswith(b'here'))
    self.assertEqual(self._held(), before + 1)
    from cutienator.QtCore import QCoreApplication, QEvent
    context.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertIn(b'404', _ask(self.app, port, '/gone').split(b'\r\n')[0])
    self.assertEqual(self._held(), before + 1)

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_missing_and_after_request_handlers(self) -> None:
    """The handler of requests no rule takes, kept until Qt lets go of
    it, and the handlers Qt calls with each response."""
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder,
                                         QHttpServerResponse)
    S = QHttpServerResponder.StatusCode
    server, port = self._server()
    before = self._held()
    seen = []

    def missing(request: QHttpServerRequest,
                responder: QHttpServerResponder) -> None:
      """Answers 403."""
      seen.append(request.url().path())
      responder.write(S.Forbidden)

    self._orSkip(lambda: server.setMissingHandler(server, missing))
    self.assertEqual(self._held(), before + 1)
    self.assertIn(b'403', _ask(self.app, port, '/a').split(b'\r\n')[0])
    self.assertEqual(seen, ['/a'])
    server.setMissingHandler(server, lambda request: seen.append('alone'))
    self.assertEqual(self._held(), before + 1)
    _ask(self.app, port, '/b')
    self.assertEqual(seen[-1], 'alone')

    def stamp(request: QHttpServerRequest,
              response: QHttpServerResponse) -> None:
      """Puts a header on each response."""
      headers = response.headers()
      headers.append('X-Stamp', 'cute')
      response.setHeaders(headers)

    server.addAfterRequestHandler(server, stamp)
    self.assertEqual(self._held(), before + 2)

    def viaResponse(request: QHttpServerRequest,
                    responder: QHttpServerResponder) -> None:
      """Answers by 'responseImpl', which calls the stamp."""
      server.responseImpl(
          lambda: 'hello', request, responder, ())

    server.setMissingHandler(server, viaResponse)
    answer = _ask(self.app, port, '/c')
    self.assertIn(b'x-stamp: cute', answer.lower())
    self.assertTrue(answer.endswith(b'hello'))

    def number(request: QHttpServerRequest,
               responder: QHttpServerResponder) -> None:
      """A handler giving a number, of which C++ makes no response."""
      server.responseImpl(lambda: 200, request, responder, ())

    server.setMissingHandler(server, number)
    with self.assertRaises(TypeError):
      _ask(self.app, port, '/number')

    def boom(request: QHttpServerRequest) -> None:
      """Raises."""
      raise KeyError('in the missing handler')

    server.setMissingHandler(server, boom)
    with self.assertRaises(KeyError):
      _ask(self.app, port, '/boom')
    server.clearMissingHandler()
    self.assertEqual(self._held(), before + 1)
    self.assertIn(b'404', _ask(self.app, port, '/d').split(b'\r\n')[0])
    for bad in (lambda a, b, c: None, 5):
      with self.assertRaises(TypeError):
        server.setMissingHandler(server, bad)
      with self.assertRaises(TypeError):
        server.addAfterRequestHandler(server, bad)
    self.assertEqual(self._held(), before + 1)

  def test_handlers_let_go_with_the_server(self) -> None:
    """Methods of the server as handlers, read through the class and
    through the server, called on it; every handler let go when Qt
    removes the server, as Python holds no context."""
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtHttpServer import (QHttpServer, QHttpServerRequest,
                                         QHttpServerResponder)
    from cutienator.QtNetwork import QHostAddress, QTcpServer

    class Server(QHttpServer):
      """A server whose methods are handlers."""

      def missing(self, request: QHttpServerRequest,
                  responder: QHttpServerResponder) -> None:
        """Answers 410."""
        responder.write(QHttpServerResponder.StatusCode.Gone)

      def page(self, number: int) -> str:
        """Says the class it was called on."""
        return 'page %d of %s' % (number, type(self).__name__)

    server = Server()
    tcp = QTcpServer()
    local = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
    self.assertTrue(tcp.listen(local, 0))
    self.assertTrue(server.bind(tcp))
    port = tcp.serverPort()
    before = self._held()
    self._orSkip(lambda: server.setMissingHandler(server, server.missing))
    server.addAfterRequestHandler(server, lambda request: None)
    self.assertIn(b'410', _ask(self.app, port, '/x').split(b'\r\n')[0])
    count = 2
    try:
      server.route('/p/<arg>', server.page)
      server.route('/q/<arg>', server, Server.page)
      count = 4
      self.assertTrue(
          _ask(self.app, port, '/p/1').endswith(b'page 1 of Server'))
      self.assertTrue(
          _ask(self.app, port, '/q/2').endswith(b'page 2 of Server'))
    except NotImplementedError:
      pass
    self.assertEqual(self._held(), before + count)
    #  A responder Python removes after its server ends the program (the
    #  ledger's P98), so those left here go first.
    gc.collect()
    server.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertEqual(self._held(), before)

  def test_kept_responder(self) -> None:
    """A responder a handler keeps answers later, and is Python's."""
    from cutienator.QtHttpServer import QHttpServerResponder
    server, port = self._server()
    kept = []
    self._orSkip(lambda: server.setMissingHandler(
        server, lambda request, responder: kept.append(responder)))
    got = []

    def client() -> None:
      """Asks, and waits for the late answer."""
      data = b''
      with socket.create_connection(('127.0.0.1', port), 5) as connection:
        connection.sendall(b'GET /later HTTP/1.1\r\nHost: x\r\n'
                           b'Connection: close\r\n\r\n')
        while True:
          chunk = connection.recv(4096)
          if not chunk:
            break
          data += chunk
      got.append(data)

    thread = threading.Thread(target=client)
    thread.start()
    _pump(self.app, lambda: bool(kept), 3)
    _pump(self.app, lambda: False, 0.1)
    self.assertEqual(got, [])
    responder = kept.pop()
    self.assertTrue(responder.uglySide.isOwned())
    responder.write(QHttpServerResponder.StatusCode.Accepted)
    _pump(self.app, lambda: bool(got), 3)
    thread.join()
    self.assertIn(b'202', got[0].split(b'\r\n')[0])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServerRouter  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_add_rule(self) -> None:
    """A rule handed to the router with the handler it calls, the types
    read off the handler, or given after it; what Python refuses stays
    out of C++."""
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerRouterRule)
    Get = QHttpServerRequest.Method.Get
    server, port = self._server()
    router = server.router()

    def page(number: int) -> str:
      """Gives text of the number."""
      return 'rule %d' % number

    handler = server.createRouteHandler(server, page, (int,))
    rule = QHttpServerRouterRule('/rule/<arg>', Get, server, handler)
    added = self._orSkip(lambda: router.addRule(rule, page))
    self.assertIsInstance(added, QHttpServerRouterRule)
    self.assertTrue(_ask(self.app, port, '/rule/5').endswith(b'rule 5'))
    #  Qt's from here on: handed again it would be removed twice.
    with self.assertRaises(RuntimeError):
      router.addRule(rule, page)
    handler = server.createRouteHandler(server, page, (int,))
    other = QHttpServerRouterRule('/other/<arg>', Get, server, handler)
    self.assertIsInstance(router.addRule(other, page), QHttpServerRouterRule)
    self.assertTrue(_ask(self.app, port, '/other/6').endswith(b'rule 6'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAbstractOAuth2  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_network_request_modifier(self) -> None:
    """The function Qt calls with each request of a flow, which changes
    it in place, held until Qt lets go of it."""
    from cutienator.QtCore import QByteArray, QObject, QUrl
    from cutienator.QtNetwork import QNetworkAccessManager, QNetworkRequest
    from cutienator.QtNetworkAuth import (QAbstractOAuth,
                                          QOAuth2DeviceAuthorizationFlow)
    import cutienator.QtNetworkAuth._q_abstract_o_auth2 as module
    listener = socket.socket()
    listener.bind(('127.0.0.1', 0))
    listener.listen(5)
    port = listener.getsockname()[1]
    heard = []  # type: List[bytes]

    def serve() -> None:
      """Reads one request and answers 400."""
      listener.settimeout(5)
      try:
        connection, _ = listener.accept()
        connection.settimeout(2)
        data = b''
        while b'\r\n\r\n' not in data:
          chunk = connection.recv(4096)
          if not chunk:
            break
          data += chunk
        heard.append(data)
        connection.sendall(b'HTTP/1.1 400 Bad Request\r\nContent-Length: 0'
                           b'\r\nConnection: close\r\n\r\n')
        connection.close()
      except OSError as error:
        heard.append(repr(error).encode())

    thread = threading.Thread(target=serve)
    thread.start()
    manager = QNetworkAccessManager()
    flow = QOAuth2DeviceAuthorizationFlow(manager)
    flow.setAuthorizationUrl(QUrl('http://127.0.0.1:%d/device' % port))
    flow.setTokenUrl(QUrl('http://127.0.0.1:%d/token' % port))
    flow.setClientIdentifier('cute-client')
    seen = []

    def modify(request: QNetworkRequest,
               stage: QAbstractOAuth.Stage) -> None:
      """Puts a header on the request."""
      seen.append(stage)
      request.setRawHeader(QByteArray(b'X-Device'), QByteArray(b'cute'))

    try:
      self._orSkip(lambda: flow.setNetworkRequestModifier(flow, modify))
      held = module.__request_modifiers__[0]
      count = len(held)
      flow.grant()
      self.assertEqual(seen, [QAbstractOAuth.Stage.RequestingAuthorization])
      _pump(self.app, lambda: bool(heard))
    finally:
      thread.join()
      listener.close()
    self.assertIn(b'x-device: cute', heard[0].lower())
    flow.setNetworkRequestModifier(
        flow, lambda request: seen.append(type(request).__name__))
    self.assertEqual(len(held), count)
    flow.grant()
    self.assertEqual(seen[-1], 'QNetworkRequest')

    class Receiver(QObject):
      """A context whose method is the function."""

      def slot(self, request: Any, stage: Any) -> None:
        """Says it was called on the context."""
        seen.append(self)

    receiver = Receiver()
    flow.setNetworkRequestModifier(receiver, Receiver.slot)
    flow.grant()
    self.assertIs(seen[-1], receiver)

    def boom(request: Any) -> None:
      """Raises."""
      raise LookupError('in the modifier')

    flow.setNetworkRequestModifier(flow, boom)
    with self.assertRaises(LookupError):
      flow.grant()
      self.app.processEvents()
    flow.clearNetworkRequestModifier()
    self.assertEqual(len(held), count - 1)
    for bad in (lambda a, b, c: None, 5):
      with self.assertRaises(TypeError):
        flow.setNetworkRequestModifier(flow, bad)
    self.assertEqual(len(held), count - 1)
