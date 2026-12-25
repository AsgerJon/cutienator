"""
TestAccess fetches from a server of Python's own on this machine. By hand:
Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QEventLoop, QIODevice, QJsonDocument
from cutienator.QtCore import QJsonParseError, QMap, QTimer, QUrl, QVariant
from cutienator.QtNetwork import QHttpMultiPart, QHttpPart
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkDiskCache
from cutienator.QtNetwork import QNetworkProxy, QNetworkReply
from cutienator.QtNetwork import QNetworkRequest, QRestAccessManager
from cutienator.QtNetwork import QRestReply

from tests.in_folder import InFolder

ERROR = QNetworkReply.NetworkError
CODE = QNetworkRequest.Attribute


class Handler(BaseHTTPRequestHandler):
  """Says what it was asked, as JSON; a few paths have an answer of their
  own."""

  protocol_version = 'HTTP/1.1'

  def answer(self) -> None:
    """Answers any verb."""
    size = int(self.headers.get('Content-Length', 0))
    body = self.rfile.read(size)
    self.server.asked.append((self.command, self.path))
    code, more = 200, {}
    data = json.dumps({
        'verb': self.command, 'path': self.path,
        'body': body.decode('latin-1'),
        'word': self.headers.get('X-Word', '')}).encode()
    if self.path == '/none':
      code, data = 404, b'nothing here'
    elif self.path == '/there':
      code, data, more = 302, b'', {'Location': '/here'}
    elif self.path == '/kept':
      data, more = b'kept', {'Cache-Control': 'max-age=600'}
    elif self.path == '/cookie':
      data = self.headers.get('Cookie', 'none').encode()
      more = {'Set-Cookie': 'a=5; Path=/'}
    self.send_response(code)
    self.send_header('Content-Type', 'application/json')
    self.send_header('Content-Length', str(len(data)))
    for name, value in more.items():
      self.send_header(name, value)
    self.end_headers()
    if self.command != 'HEAD':
      self.wfile.write(data)

  do_GET = do_POST = do_PUT = do_DELETE = do_HEAD = do_PATCH = answer
  do_HAY = answer

  def log_message(self, *args: Any) -> None:
    """Nothing is written down."""


class TestAccess(InFolder):
  """QNetworkAccessManager, QNetworkReply, QRestAccessManager, QRestReply and
  QNetworkDiskCache."""

  @classmethod
  def setUpClass(cls) -> None:
    """The server, in a thread of its own."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    cls.server.daemon_threads = True
    thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
    thread.start()
    cls.addClassCleanup(thread.join)
    cls.addClassCleanup(cls.server.server_close)
    cls.addClassCleanup(cls.server.shutdown)

  def setUp(self) -> None:
    """One that asks, and nothing asked so far."""
    super().setUp()
    self.server.asked = []
    self.manager = QNetworkAccessManager()
    self.manager.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))

  def request(self, path: str) -> QNetworkRequest:
    """Gives a request to the server."""
    return QNetworkRequest(QUrl('http://127.0.0.1:%d%s' % (
        self.server.server_address[1], path)))

  def wait(self, reply: QNetworkReply) -> QNetworkReply:
    """Waits until an answer is there."""
    loop = QEventLoop()
    reply.finished.connect(loop.quit)
    QTimer.singleShot(30000, loop.quit)
    if not reply.isFinished():
      loop.exec()
    self.assertTrue(reply.isFinished())
    return reply

  def test_asked_and_answered(self) -> None:
    """The verb, a line of the head, and what came."""
    request = self.request('/a?b=c')
    request.setRawHeader(b'X-Word', b'hay')
    reply = self.manager.get(request)
    self.assertTrue(reply.isRunning())
    self.assertFalse(reply.isFinished())
    self.assertEqual(
        reply.operation(), QNetworkAccessManager.Operation.GetOperation)
    self.assertIs(reply.manager(), self.manager)
    self.wait(reply)
    self.assertFalse(reply.isRunning())
    self.assertEqual(reply.error(), ERROR.NoError)
    self.assertEqual(
        reply.attribute(CODE.HttpStatusCodeAttribute).toInt()[0], 200)
    self.assertEqual(
        reply.header(QNetworkRequest.KnownHeaders.ContentTypeHeader)
        .toString(), 'application/json')
    self.assertTrue(reply.hasRawHeader('content-length'))
    self.assertEqual(
        bytes(reply.rawHeader('Content-Type')), b'application/json')
    self.assertIn(b'content-type', [
        bytes(each).lower() for each in reply.rawHeaderList()])
    self.assertEqual(reply.url(), request.url())
    self.assertEqual(reply.request().url(), request.url())
    told = json.loads(bytes(reply.readAll()))
    self.assertEqual((told['verb'], told['path'], told['word']),
                     ('GET', '/a?b=c', 'hay'))
    self.assertIn('http', [*self.manager.supportedSchemes()])

  def test_verbs(self) -> None:
    """With bytes, with a device, with parts, and one of our own."""
    device = QBuffer()
    device.setData(b'of a device')
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    one = self.manager
    kind = QNetworkRequest.KnownHeaders.ContentTypeHeader

    def request() -> QNetworkRequest:
      """One that says what it carries."""
      out = self.request('/x')
      out.setHeader(kind, QVariant('text/plain'))
      return out

    for reply, verb, body in (
        (one.post(request(), b'abc'), 'POST', 'abc'),
        (one.post(request(), device), 'POST', 'of a device'),
        (one.put(request(), b'abc'), 'PUT', 'abc'),
        (one.deleteResource(request()), 'DELETE', ''),
        (one.sendCustomRequest(request(), b'HAY', b'own'), 'HAY', 'own')):
      with self.subTest(verb=verb, body=body):
        told = json.loads(bytes(self.wait(reply).readAll()))
        self.assertEqual((told['verb'], told['body']), (verb, body))
    self.assertEqual(bytes(self.wait(one.head(request())).readAll()), b'')
    parts = QHttpMultiPart(QHttpMultiPart.ContentType.FormDataType)
    part = QHttpPart()
    part.setHeader(QNetworkRequest.KnownHeaders.ContentDispositionHeader,
                   QVariant('form-data; name="text"'))
    part.setBody(b'in a part')
    parts.append(part)
    told = json.loads(bytes(self.wait(
        one.post(self.request('/parts'), parts)).readAll()))
    self.assertIn('in a part', told['body'])
    self.assertIn(bytes(parts.boundary()).decode(), told['body'])

  def test_not_there(self) -> None:
    """A path nobody knows, one that leads elsewhere, and one stopped."""
    told = []
    reply = self.manager.get(self.request('/none'))
    reply.errorOccurred.connect(told.append)
    self.wait(reply)
    self.assertEqual(reply.error(), ERROR.ContentNotFoundError)
    self.assertEqual(told, [ERROR.ContentNotFoundError])
    self.assertEqual(bytes(reply.readAll()), b'nothing here')
    went = []
    reply = self.manager.get(self.request('/there'))
    reply.redirected.connect(went.append)
    self.wait(reply)
    self.assertEqual([each.path() for each in went], ['/here'])
    self.assertEqual(reply.url().path(), '/here')
    policy = QNetworkRequest.RedirectPolicy.ManualRedirectPolicy
    self.manager.setRedirectPolicy(policy)
    self.assertEqual(self.manager.redirectPolicy(), policy)
    reply = self.wait(self.manager.get(self.request('/there')))
    self.assertEqual(
        reply.attribute(CODE.HttpStatusCodeAttribute).toInt()[0], 302)
    reply = self.manager.get(self.request('/a'))
    reply.abort()
    self.assertEqual(reply.error(), ERROR.OperationCanceledError)

  def test_kept_by_the_manager(self) -> None:
    """Cookies come back, and settings stay."""
    first = self.wait(self.manager.get(self.request('/cookie')))
    self.assertEqual(bytes(first.readAll()), b'none')
    again = self.wait(self.manager.get(self.request('/cookie')))
    self.assertEqual(bytes(again.readAll()), b'a=5')
    cookies = self.manager.cookieJar().cookiesForUrl(
        self.request('/').url())
    self.assertEqual([bytes(each.name()) for each in cookies], [b'a'])
    self.manager.setTransferTimeout(5000)
    self.assertEqual(self.manager.transferTimeout(), 5000)
    self.assertFalse(self.manager.autoDeleteReplies())
    self.manager.setAutoDeleteReplies(True)
    self.assertTrue(self.manager.autoDeleteReplies())
    self.manager.setStrictTransportSecurityEnabled(True)
    self.assertTrue(self.manager.isStrictTransportSecurityEnabled())

  def test_store(self) -> None:
    """What was fetched once is not asked for again."""
    store = QNetworkDiskCache()
    store.setCacheDirectory('%s/store' % self.folder)
    self.assertTrue(
        store.cacheDirectory().startswith('%s/store' % self.folder))
    store.setMaximumCacheSize(1 << 20)
    self.assertEqual(store.maximumCacheSize(), 1 << 20)
    self.manager.setCache(store)
    self.assertIs(self.manager.cache(), store)
    request = self.request('/kept')
    request.setAttribute(CODE.CacheLoadControlAttribute, QVariant(
        QNetworkRequest.CacheLoadControl.PreferCache.value))
    for isKept in (False, True):
      reply = self.wait(self.manager.get(request))
      self.assertEqual(bytes(reply.readAll()), b'kept')
      self.assertEqual(
          reply.attribute(CODE.SourceIsFromCacheAttribute).toBool(), isKept)
    self.assertEqual(self.server.asked, [('GET', '/kept')])
    self.assertGreater(store.cacheSize(), 0)
    self.assertTrue(store.metaData(request.url()).isValid())
    device = store.data(request.url())
    self.assertEqual(bytes(device.readAll()), b'kept')
    device.close()
    self.assertTrue(store.remove(request.url()))
    self.assertFalse(store.metaData(request.url()).isValid())
    store.clear()
    self.assertEqual(store.cacheSize(), 0)

  def test_rest(self) -> None:
    """A function of the program is called with the answer."""
    one, got, loop = QRestAccessManager(self.manager), [], QEventLoop()
    self.assertIs(one.networkAccessManager(), self.manager)

    def take(reply: QRestReply) -> None:
      """Notes all that an answer tells."""
      problem = QJsonParseError()
      told = reply.readJson(problem)
      got.append((reply.httpStatus(), reply.isSuccess(), reply.hasError(),
                  None if told is None else told['verb'].toString()))
      loop.quit()

    QTimer.singleShot(60000, loop.quit)
    data = QJsonDocument.fromJson(b'{"a": 1}')
    held = [
        one.get(self.request('/a'), None, take),
        one.post(self.request('/a'), data, None, take),
        one.put(self.request('/a'), QByteArray(b'x'), None, take),
        one.patch(self.request('/a'), QMap[str, QVariant](
            {'a': QVariant(1)}), None, take),
        one.deleteResource(self.request('/a'), None, take),
        one.get(self.request('/none'), None, take)]
    while len(got) < len(held):
      loop.exec()
    self.assertEqual(
        sorted((row for row in got if row[1]), key=lambda row: row[3]),
        [(200, True, False, verb) for verb in (
            'DELETE', 'GET', 'PATCH', 'POST', 'PUT')])
    self.assertEqual([row for row in got if not row[1]],
                     [(404, False, False, None)])
    answer = QRestReply(self.wait(one.get(self.request('/a'))))
    self.assertTrue(answer.isHttpStatusSuccess())
    self.assertEqual(answer.error(), ERROR.NoError)
    self.assertIn('"verb": "GET"', answer.readText())
    self.assertEqual(bytes(answer.readBody()), b'')
