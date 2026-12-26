"""
TestOwnReply has a program answer requests itself, with a reply of its own
and a manager that hands it out. By hand: Charon leaves what works on the
network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List, Optional

from cutienator.QtCore import QByteArray, QCoreApplication, QDateTime
from cutienator.QtCore import QIODevice, QStringList, QTimer, QUrl, QVariant
from cutienator.QtNetwork import QHstsPolicy, QHttpHeaders
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkProxy
from cutienator.QtNetwork import QNetworkProxyFactory, QNetworkReply
from cutienator.QtNetwork import QNetworkRequest, QSslConfiguration
from cutienator.QtNetwork import QSslError

from tests.kept_test import KeptTest

GET = QNetworkAccessManager.Operation.GetOperation
KNOWN, ATTRIBUTE = QNetworkRequest.KnownHeaders, QNetworkRequest.Attribute


class Answer(QNetworkReply):
  """A reply whose words lie in Python."""

  def __init__(self, request: QNetworkRequest, words: bytes,
               kind: QNetworkAccessManager.Operation = GET) -> None:
    """Has all of it at once, and says so in a moment."""
    super().__init__()
    self.words, self.stopped, self.ignored = words, 0, []  # type: Any
    self.setRequest(request)
    self.setUrl(request.url())
    self.setOperation(kind)
    self.setHeader(KNOWN.ContentLengthHeader, QVariant(len(words)))
    self.setRawHeader(b'X-Word', b'hay')
    self.setAttribute(ATTRIBUTE.HttpStatusCodeAttribute, QVariant(200))
    self.open(QIODevice.OpenModeFlag.ReadOnly)
    QTimer.singleShot(0, self.finish)

  def finish(self) -> None:
    """Tells that it is all there."""
    self.setFinished(True)
    self.readyRead.emit()
    self.finished.emit()

  def abort(self) -> None:
    """Stops."""
    self.stopped += 1
    self.setError(
        QNetworkReply.NetworkError.OperationCanceledError, 'stopped')

  def bytesAvailable(self) -> int:
    """How much is left."""
    return len(self.words) + super().bytesAvailable()

  def readData(self, data: memoryview, size: int) -> int:
    """Gives some of it."""
    given, self.words = self.words[:size], self.words[size:]
    data[:len(given)] = given
    return len(given)

  def ignoreSslErrorsImplementation(self, errors: List[QSslError]) -> None:
    """Notes what is taken all the same."""
    self.ignored.extend(errors)


class Manager(QNetworkAccessManager):
  """A manager that knows one scheme, and answers it itself."""

  def __init__(self) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.asked = []  # type: List[Any]

  def createRequest(self, kind: QNetworkAccessManager.Operation,
                    request: QNetworkRequest,
                    data: Optional[QIODevice] = None) -> QNetworkReply:
    """Answers what is asked of 'hay', and hands on the rest."""
    self.asked.append((kind, request.url().toString()))
    if request.url().scheme() != 'hay':
      return super().createRequest(kind, request, data)
    return Answer(request, b'one\ntwo', kind)

  def supportedSchemes(self) -> QStringList:
    """Its own, and those Qt has."""
    return QStringList([*super().supportedSchemes(), 'hay'])


class TestOwnReply(KeptTest):
  """QNetworkReply and QNetworkAccessManager."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application. Nothing goes out of this machine:
    all is sent to a port nobody listens at."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.nowhere = QNetworkProxy(
        QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1', 9)

  def test_answered(self) -> None:
    """By a program, as any other reply."""
    one, told = Manager(), []
    one.setProxy(self.nowhere)
    one.finished.connect(told.append)
    reply = one.get(QNetworkRequest(QUrl('hay:stack')))
    self.assertIsInstance(reply, Answer)
    self.assertIs(reply.manager(), one)
    self.assertTrue(reply.isRunning())
    self.assertFalse(reply.isFinished())
    self.assertTrue(reply.isSequential())
    self.until(lambda: told)
    self.assertEqual(told, [reply])
    self.assertTrue(reply.isFinished())
    self.assertFalse(reply.isRunning())
    self.assertEqual(reply.operation(), GET)
    self.assertEqual(reply.url(), QUrl('hay:stack'))
    self.assertEqual(reply.request().url(), QUrl('hay:stack'))
    self.assertEqual(reply.header(KNOWN.ContentLengthHeader).value(), 7)
    self.assertEqual(bytes(reply.rawHeader('X-Word')), b'hay')
    self.assertEqual(reply.attribute(
        ATTRIBUTE.HttpStatusCodeAttribute).value(), 200)
    self.assertEqual(reply.bytesAvailable(), 7)
    self.assertEqual(bytes(reply.readLine()), b'one\n')
    self.assertEqual(bytes(reply.readAll()), b'two')
    self.assertEqual(one.asked, [(GET, 'hay:stack')])
    self.assertIn('hay', [*one.supportedSchemes()])

  def test_every_way(self) -> None:
    """Each way to ask comes to the one function."""
    one, kind = Manager(), QNetworkAccessManager.Operation
    request, data = QNetworkRequest(QUrl('hay:a')), QByteArray(b'data')
    calls = (
        (one.head, (), kind.HeadOperation), (one.get, (), GET),
        (one.get, (data,), GET), (one.post, (data,), kind.PostOperation),
        (one.post, (), kind.PostOperation),
        (one.put, (data,), kind.PutOperation),
        (one.put, (), kind.PutOperation),
        (one.deleteResource, (), kind.DeleteOperation))
    replies = []
    for call, args, wanted in calls:
      replies.append(call(request, *args))
      self.assertIsInstance(replies[-1], Answer)
      self.assertEqual(one.asked[-1][0], wanted)
    replies.append(one.sendCustomRequest(request, QByteArray(b'LIST')))
    replies.append(one.sendCustomRequest(request, QByteArray(b'LIST'), data))
    self.assertEqual(
        [each[0] for each in one.asked[-2:]], [kind.CustomOperation] * 2)
    self.assertEqual(replies[-1].request().attribute(
        ATTRIBUTE.CustomVerbAttribute).value(), QByteArray(b'LIST'))
    self.until(lambda: all(each.isFinished() for each in replies))

  def test_settings_of_a_reply(self) -> None:
    """What a program sets in its reply is read by everybody."""
    one = Answer(QNetworkRequest(QUrl('hay:a')), b'')
    many = QHttpHeaders()
    many.append('X-One', '1')
    many.append('X-Two', '2')
    one.setHeaders(many)
    self.assertEqual(
        [bytes(each) for each in one.rawHeaderList()], [b'x-one', b'x-two'])
    self.assertEqual(one.headers().size(), 2)
    one.setWellKnownHeader(
        QHttpHeaders.WellKnownHeader.ContentType, b'text/plain')
    self.assertEqual(
        one.header(KNOWN.ContentTypeHeader).value(), 'text/plain')
    self.assertTrue(one.hasRawHeader('content-type'))
    self.assertEqual(len(one.rawHeaderPairs()), 3)
    one.setReadBufferSize(100)
    self.assertEqual(one.readBufferSize(), 100)
    self.assertEqual(one.error(), QNetworkReply.NetworkError.NoError)
    one.abort()
    self.assertEqual(
        one.error(), QNetworkReply.NetworkError.OperationCanceledError)
    self.assertEqual(one.errorString(), 'stopped')
    one.close()
    self.assertFalse(one.isOpen())

  def test_sealed(self) -> None:
    """What a reply is told of what seals it."""
    one = Answer(QNetworkRequest(QUrl('hay:a')), b'')
    self.assertIsInstance(one.sslConfiguration(), QSslConfiguration)
    one.setSslConfiguration(QSslConfiguration.defaultConfiguration())
    error = QSslError(QSslError.SslError.SelfSignedCertificate)
    one.ignoreSslErrors([error])
    self.assertEqual(one.ignored, [error])
    one.ignoreSslErrors()
    self.assertEqual(one.ignored, [error])

  def test_manager(self) -> None:
    """What a manager is told, and what it keeps."""
    one = QNetworkAccessManager()
    one.setProxy(self.nowhere)
    self.assertEqual(one.proxy().port(), 9)
    self.assertIn('http', [*one.supportedSchemes()])
    self.assertIn('http', [*one.supportedSchemesImplementation()])
    one.setTransferTimeout(700)
    self.assertEqual(one.transferTimeoutAsDuration(), 700)
    one.clearAccessCache()
    one.clearConnectionCache()
    one.setStrictTransportSecurityEnabled(True)
    policy = QHstsPolicy()
    policy.setHost('charon.test')
    policy.setExpiry(QDateTime.currentDateTimeUtc().addDays(3))
    one.addStrictTransportSecurityHosts([policy])
    self.assertEqual(
        [each.host() for each in one.strictTransportSecurityHosts()],
        ['charon.test'])
    self.assertFalse(one.isStrictTransportSecurityStoreEnabled())

  def test_way_out(self) -> None:
    """A class of a program says which way each request goes."""
    asked, nowhere = [], self.nowhere

    class Ways(QNetworkProxyFactory):
      """Sends all to where nobody listens."""

      def queryProxy(self, query: Any) -> List[QNetworkProxy]:
        """Notes who asks."""
        asked.append(query.url().host())
        return [nowhere]

    one, ways = QNetworkAccessManager(), Ways()
    one.setProxyFactory(ways)
    self.assertIs(one.proxyFactory(), ways)
    one.connectToHost('charon.test', 80)
    reply = one.get(QNetworkRequest(QUrl('http://charon.test/a')))
    self.until(reply.isFinished)
    errors = QNetworkReply.NetworkError
    self.assertEqual(reply.error(), errors.ProxyConnectionRefusedError)
    self.assertIn('charon.test', asked)
