"""
TestStubsByHandG17QtHelpMore tests the stubs written by hand on
2026-12-06 in QHttpServerConfiguration ('setWhitelist', 'whitelist',
'setBlacklist', 'blacklist': a QSpan of pairs), QHttpServerRouter
('addRuleImpl': a std::unique_ptr and a list in braces),
QHttpServerRouterRule ('createPathRegexp': a list in braces) and
QHttpServer ('sendResponse': values moved in). The two stubs of
QHelpEngineCore of the group stay: they give a QFuture, which cutienator
has no cute class of. They run against the real target files, with real
requests over a socket of this machine. Where a check stands on a ritual
the target files here do not have yet (one written by hand on
2026-12-06), it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest

import socket
import sys
import threading
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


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


def _ask(app: Any, port: int, path: str) -> bytes:
  """Sends one GET request to the server at 'port' from a thread, runs
  the events of Qt until the answer is in, and gives the answer. What a
  handler raised is raised here, after the thread is done."""
  got = []  # type: List[bytes]

  def client() -> None:
    """Asks and reads the answer to the end."""
    data = b''
    try:
      with socket.create_connection(('127.0.0.1', port), 5) as connection:
        connection.sendall(
            b'GET %s HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n'
            % path.encode())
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
    while thread.is_alive():
      app.processEvents()
      thread.join(0.01)
  return got[0] if got else b''


class TestStubsByHandG17QtHelpMore(BaseTest):
  """The stubs of QtHttpServer of the group, written by hand."""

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

  def _server(self) -> Tuple[Any, int]:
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServerConfiguration   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkSubnets(self, setter: str, getter: str) -> None:
    """One pair of the four functions: set and read back, edge values,
    copies, and what is refused before C++."""
    from cutienator.QtHttpServer import QHttpServerConfiguration
    from cutienator.QtNetwork import QHostAddress
    config = QHttpServerConfiguration()
    self.assertEqual(self._orSkip(lambda: getattr(config, getter)()), [])
    first = QHostAddress('10.0.0.0')
    second = QHostAddress('fe80::')
    getattr(config, setter)([(first, 8), [second, 10]])
    got = getattr(config, getter)()
    self.assertIsInstance(got, list)
    self.assertEqual(len(got), 2)
    for (address, netmask), (wanted, mask) in zip(
        got, [(first, 8), (second, 10)]):
      self.assertIsInstance(address, QHostAddress)
      self.assertEqual(address.toString(), wanted.toString())
      self.assertIsNot(address, wanted)
      self.assertEqual(netmask, mask)
    #  Copies: changing what was read changes nothing in Qt, and the
    #  objects handed over stay Python's.
    got[0][0].setAddress('1.2.3.4')
    got.clear()
    self.assertEqual(getattr(config, getter)()[0][0].toString(), '10.0.0.0')
    self.assertEqual(first.toString(), '10.0.0.0')
    #  A generator, and the edge values of C++'s 'int'.
    edges = (-2 ** 31, 2 ** 31 - 1)
    getattr(config, setter)((first, mask) for mask in edges)
    self.assertEqual(
        [mask for _, mask in getattr(config, getter)()], [*edges])
    #  Refused before C++: the configuration keeps what it had.
    before = [mask for _, mask in getattr(config, getter)()]
    for bad, error in (
        (5, TypeError),
        ([5], TypeError),
        (['ab'], TypeError),
        ([(first,)], TypeError),
        ([(first, 8, 9)], TypeError),
        ([('10.0.0.0', 8)], TypeError),
        ([(first, True)], TypeError),
        ([(first, 8.0)], TypeError),
        ([(first, 8), (first, 2 ** 31)], OverflowError),
        ([(first, -2 ** 31 - 1)], OverflowError),
    ):
      with self.assertRaises(error):
        getattr(config, setter)(bad)
      self.assertEqual(
          [mask for _, mask in getattr(config, getter)()], before)

    def broken() -> Any:
      """Yields one subnet, then raises a TypeError of its own."""
      yield first, 8
      raise TypeError('of the iterable itself')

    #  What the iterable raises comes as it is, not as 'no iterable'.
    with self.assertRaisesRegex(TypeError, 'of the iterable itself'):
      getattr(config, setter)(broken())
    self.assertEqual(
        [mask for _, mask in getattr(config, getter)()], before)
    getattr(config, setter)([])
    self.assertEqual(getattr(config, getter)(), [])

  def test_whitelist(self) -> None:
    """setWhitelist and whitelist."""
    self._checkSubnets('setWhitelist', 'whitelist')

  def test_blacklist(self) -> None:
    """setBlacklist and blacklist."""
    self._checkSubnets('setBlacklist', 'blacklist')

  def test_subnets_apart_and_compared(self) -> None:
    """The two lists are apart, and the configurations compare by them,
    as Qt's operator== does."""
    from cutienator.QtHttpServer import QHttpServerConfiguration
    from cutienator.QtNetwork import QHostAddress
    one, two = QHttpServerConfiguration(), QHttpServerConfiguration()
    subnet = (QHostAddress('192.168.0.0'), 16)
    self._orSkip(lambda: one.setWhitelist([subnet]))
    self.assertEqual(one.blacklist(), [])
    self.assertNotEqual(one, two)
    two.setWhitelist([subnet])
    self.assertEqual(one, two)
    copied = QHttpServerConfiguration(one)
    self.assertEqual(copied.whitelist()[0][1], 16)

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_subnets_refuse_server(self) -> None:
    """A server with a blacklist holding this machine answers it 403
    first, as Qt's configuration says; one whose whitelist holds it, 200.
    (Qt's code goes on to the route after the 403 and writes its answer
    after it, so the status line is what tells.)"""
    from cutienator.QtHttpServer import QHttpServerConfiguration
    from cutienator.QtNetwork import QHostAddress
    server, port = self._server()
    server.route('/page', lambda: 'page')
    self.assertTrue(_ask(self.app, port, '/page').endswith(b'page'))
    config = QHttpServerConfiguration()
    local = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
    self._orSkip(lambda: config.setBlacklist([(local, 32)]))
    server.setConfiguration(config)
    status = _ask(self.app, port, '/page').split(b'\r\n')[0]
    self.assertIn(b'403', status)
    config.setBlacklist([])
    config.setWhitelist([(local, 32)])
    server.setConfiguration(config)
    status = _ask(self.app, port, '/page').split(b'\r\n')[0]
    self.assertIn(b'200', status)
    #  A whitelist without this machine refuses it as well.
    config.setWhitelist([(QHostAddress('10.0.0.0'), 8)])
    server.setConfiguration(config)
    status = _ask(self.app, port, '/page').split(b'\r\n')[0]
    self.assertIn(b'403', status)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServerRouterRule and QHttpServerRouter  # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _rule(self, server: Any, path: str) -> Any:
    """Gives a new rule of 'path' calling a handler of one int."""
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerRouterRule)

    def page(number: int) -> str:
      """Gives text of the number."""
      return 'impl %d' % number

    handler = server.createRouteHandler(server, page, (int,))
    return QHttpServerRouterRule(
        path, QHttpServerRequest.Method.Get, server, handler)

  def test_create_path_regexp(self) -> None:
    """Qt's answer for types that fill the path and for types that do
    not, and what is refused before C++."""
    from cutienator.QtCore import QHash, QMetaType
    server, _ = self._server()
    converters = server.router().converters()
    rule = self._rule(server, '/x/<arg>')
    number = QMetaType.fromType(int)
    self.assertTrue(self._orSkip(
        lambda: rule.createPathRegexp([number], converters)))
    #  Any iterable, and a list of pairs for the converters.
    pairs = [(key, converters[key]) for key in converters]
    self.assertTrue(rule.createPathRegexp(iter([number]), pairs))
    self.assertTrue(rule.createPathRegexp((number,), tuple(pairs)))
    #  The path has an '<arg>' no type fills; a type with no converter.
    self.assertFalse(rule.createPathRegexp([], converters))
    self.assertFalse(rule.createPathRegexp(
        [number], QHash[QMetaType, str]()))
    self.assertFalse(rule.createPathRegexp([number], {}))
    #  A QMetaType of void stands for no piece of a path.
    void = QMetaType(QMetaType.Type.Void)
    self.assertTrue(rule.createPathRegexp([number, void], converters))
    for bad, error in (
        ((5, converters), TypeError),
        (([5], converters), TypeError),
        (([number] * 65, converters), ValueError),
        (([number], 5), TypeError),
        (([number], [(1, 'a')]), TypeError),
    ):
      with self.assertRaises(error):
        rule.createPathRegexp(*bad)

  @unittest.skip(
      "HTTP, deferred (his word of 2026-12-13, the ledger's P60): "
      "QHttpServer answers through 'sendResponse', which has no ritual")
  def test_add_rule_impl(self) -> None:
    """A rule handed to the router with the types of its handler, the
    request answered; a rule Qt refuses gives None; what Python refuses
    stays out of C++."""
    from cutienator.QtCore import QMetaType
    from cutienator.QtHttpServer import QHttpServerRouterRule
    server, port = self._server()
    router = server.router()
    rule = self._rule(server, '/impl/<arg>')
    number = QMetaType.fromType(int)
    for bad, error in (
        ((rule, 5), TypeError),
        ((rule, [5]), TypeError),
        ((rule, [number] * 65), ValueError),
        ((None, [number]), TypeError),
    ):
      with self.assertRaises(error):
        router.addRuleImpl(*bad)
    added = self._orSkip(lambda: router.addRuleImpl(rule, (number,)))
    self.assertIsInstance(added, QHttpServerRouterRule)
    self.assertIs(added, rule)
    self.assertTrue(_ask(self.app, port, '/impl/7').endswith(b'impl 7'))
    #  Qt's from here on: handed again it would be removed twice.
    with self.assertRaises(RuntimeError):
      router.addRuleImpl(rule, [number])
    #  Refused by Qt, which removes it: the path has an '<arg>' no type
    #  fills.
    other = self._rule(server, '/other/<arg>')
    self.assertIsNone(router.addRuleImpl(other, iter([])))
    with self.assertRaises(RuntimeError):
      router.addRuleImpl(other, [number])
    #  'addRuleHelper' ends with 'addRuleImpl', as Qt's does.
    third = self._rule(server, '/third/<arg>')
    self.assertIs(router.addRuleHelper(third, range(1), (int,)), third)
    self.assertTrue(_ask(self.app, port, '/third/8').endswith(b'impl 8'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QHttpServer  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_send_response(self) -> None:
    """A response sent by its responder, after the after request
    handlers changed it in place; what C++ makes a response of taken;
    what C++ refuses refused."""
    from cutienator.QtHttpServer import (QHttpServerRequest,
                                         QHttpServerResponder,
                                         QHttpServerResponse)
    S = QHttpServerResponder.StatusCode
    server, port = self._server()
    sent = []  # type: List[Any]

    def stamp(request: QHttpServerRequest,
              response: QHttpServerResponse) -> None:
      """Puts a header on each response."""
      headers = response.headers()
      headers.append('X-Stamp', 'cute')
      response.setHeaders(headers)

    server.addAfterRequestHandler(server, stamp)

    def byObject(request: QHttpServerRequest,
                 responder: QHttpServerResponder) -> None:
      """Sends a response of its own, read afterwards."""
      response = QHttpServerResponse('object', S.Accepted)
      server.sendResponse(response, request, responder)
      sent.append(response)

    server.setMissingHandler(server, byObject)
    answer = self._orSkip(lambda: _ask(self.app, port, '/a'))
    self.assertIn(b'202', answer.split(b'\r\n')[0])
    self.assertIn(b'x-stamp: cute', answer.lower())
    self.assertTrue(answer.endswith(b'object'))
    #  Qt moved nothing out: the response is whole, with the change the
    #  after request handler made.
    self.assertEqual(sent[0].statusCode(), S.Accepted)
    self.assertEqual(bytes(sent[0].data()), b'object')
    self.assertTrue(sent[0].headers().contains('X-Stamp'))
    #  Every byte and every letter, a 0 and bytes no UTF-8 among them.
    for given, body in (
        ('text', b'text'),
        (b'bytes', b'bytes'),
        (b'a\x00\xff\xfe', b'a\x00\xff\xfe'),
        (bytearray(b'b\x00c'), b'b\x00c'),
        ('x\x00é', b'x\x00\xc3\xa9'),
    ):

      def byValue(request: QHttpServerRequest,
                  responder: QHttpServerResponder,
                  value: Any = given) -> None:
        """Sends what C++ makes a response of."""
        server.sendResponse(value, request, responder)

      server.setMissingHandler(server, byValue)
      self.assertTrue(_ask(self.app, port, '/b').endswith(body))

    def byStatus(request: QHttpServerRequest,
                 responder: QHttpServerResponder) -> None:
      """Sends a status alone."""
      server.sendResponse(S.NoContent, request, responder)

    server.setMissingHandler(server, byStatus)
    self.assertIn(b'204', _ask(self.app, port, '/c').split(b'\r\n')[0])
    refused = []  # type: List[Any]

    def byBad(request: QHttpServerRequest,
              responder: QHttpServerResponder) -> None:
      """Tries what C++ makes no response of, then sends text."""
      for bad in (200, None, 2.5, object(), [b'x']):
        try:
          server.sendResponse(bad, request, responder)
        except TypeError as typeError:
          refused.append(typeError)
      server.sendResponse('after', request, responder)

    server.setMissingHandler(server, byBad)
    #  Nothing reached C++ before the text: the responder answers once.
    self.assertTrue(_ask(self.app, port, '/d').endswith(b'after'))
    self.assertEqual(len(refused), 5)
    #  What the handler raises is raised where Python was.
    server.setMissingHandler(
        server, lambda request, responder: server.sendResponse(
            200, request, responder))
    with self.assertRaises(TypeError):
      _ask(self.app, port, '/e')
    server.clearMissingHandler()
