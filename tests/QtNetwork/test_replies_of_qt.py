"""
TestRepliesOfQt asks the replies Qt itself makes for data and for files, and
has a manager of a program take every way there is to ask. Nothing goes out,
and nobody speaks HTTP. By hand: Charon leaves what works on the network to
it, and has no reply to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QUrl
from cutienator.QtNetwork import QAuthenticator, QHttpMultiPart, QHttpPart
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkProxy
from cutienator.QtNetwork import QNetworkReply, QNetworkRequest
from cutienator.QtNetwork import QSslConfiguration, QSslError
from cutienator.QtNetwork import QSslPreSharedKeyAuthenticator
from cutienator.occult import Rituals

from tests.QtNetwork.test_own_reply import Answer
from tests.in_folder import InFolder
from tests.noted_test import NotedTest

KIND = QNetworkAccessManager.Operation
SELF = QSslError.SslError.SelfSignedCertificate
NOWHERE = QNetworkProxy(QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1', 9)


class Asked(QNetworkAccessManager):
  """Answers everything itself, and keeps what was asked."""

  def __init__(self) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.asked = []  # type: List[Any]

  def createRequest(self, kind: QNetworkAccessManager.Operation,
                    request: QNetworkRequest, data: Any = None) -> Any:
    """Notes what is asked, and answers it."""
    body = bytes(data.readAll()) if data is not None else b''
    verb = request.attribute(
        QNetworkRequest.Attribute.CustomVerbAttribute).value()
    self.asked.append((kind, request.url().toString(), body,
                       bytes(verb) if verb is not None else b'',
                       request.peerVerifyName(),
                       request.sslConfiguration().peerVerifyDepth()))
    return Answer(request, b'needle', kind)


class TestRepliesOfQt(InFolder, NotedTest):
  """QNetworkReply and QNetworkAccessManager."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def parts(self) -> QHttpMultiPart:
    """Gives data in parts: one, with a word in it."""
    many, part = QHttpMultiPart(
        QHttpMultiPart.ContentType.FormDataType), QHttpPart()
    part.setBody(QByteArray(b'needle'))
    many.append(part)
    return many

  def test_made_by_qt(self) -> None:
    """A reply that holds its words from the start, and one of a file."""
    self.write('hay.txt', b'needle in the hay')
    file = QUrl.fromLocalFile(self.folder + '/hay.txt')
    manager = self.noting(QNetworkAccessManager, 'createRequest')()
    manager.setProxy(NOWHERE)
    for url, words in ((QUrl('data:,needle in the hay'),
                        b'needle in the hay'), (file, b'needle in the hay')):
      with self.subTest(url=url.scheme()):
        reply = manager.get(QNetworkRequest(url))
        self.assertNoted(manager, 'createRequest', KIND.GetOperation,
                         'QNetworkRequest', None,
                         gives=type(reply).__name__)
        self.assertIsNot(type(reply), Answer)
        self.assertTrue(reply.isSequential())
        self.until(reply.isFinished)
        reply.setReadBufferSize(100)
        self.assertEqual(reply.readBufferSize(), 100)
        reply.ignoreSslErrors()
        reply.ignoreSslErrorsImplementation([QSslError(SELF)])
        self.assertEqual(
            reply.error(), QNetworkReply.NetworkError.NoError)
        #  It is there to be read, and has nothing to seal it.
        self.assertEqual(reply.writeData(b'x'), -1)
        given = QSslConfiguration()
        reply.setSslConfigurationImplementation(
            QSslConfiguration.defaultConfiguration())
        reply.sslConfigurationImplementation(given)
        self.assertTrue(given.isNull())
        self.assertEqual(bytes(reply.readAll()), words)
        reply.close()
        self.assertFalse(reply.isOpen())

  def test_sealed_as_it_was_asked(self) -> None:
    """A reply that would come sealed says how. Nobody is there."""
    manager, request = QNetworkAccessManager(), QNetworkRequest(
        QUrl('https://127.0.0.1:9/a'))
    manager.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    how, given = QSslConfiguration.defaultConfiguration(), (
        QSslConfiguration())
    how.setPeerVerifyDepth(5)
    request.setSslConfiguration(how)
    reply = manager.get(request)
    reply.sslConfigurationImplementation(given)
    self.assertEqual(given.peerVerifyDepth(), 5)
    #  Now it is too late for another way, and Qt leaves it as it was.
    reply.setSslConfigurationImplementation(
        QSslConfiguration.defaultConfiguration())
    reply.sslConfigurationImplementation(given)
    self.assertEqual(given.peerVerifyDepth(), 5)
    self.until(reply.isFinished)
    self.assertNotEqual(reply.error(), QNetworkReply.NetworkError.NoError)

  def test_of_a_program(self) -> None:
    """What a reply does of itself with what it is told: nothing."""
    kind = self.noting(
        QNetworkReply, 'writeData', 'sslConfigurationImplementation',
        'setSslConfigurationImplementation', 'ignoreSslErrorsImplementation')

    class Bare(kind):
      """Writes the two it must."""

      def abort(self) -> None:
        """Stops nothing."""

      def readData(self, data: memoryview, size: int) -> int:
        """Has nothing."""
        return -1

    one = Bare()
    one.open(QIODevice.OpenModeFlag.ReadWrite)
    self.assertEqual(one.write(b'needle'), -1)
    self.assertNoted(one, 'writeData', b'needle', gives=-1)
    changed = QSslConfiguration.defaultConfiguration()
    changed.setPeerVerifyDepth(5)
    one.setSslConfiguration(changed)
    self.assertNoted(
        one, 'setSslConfigurationImplementation', 'QSslConfiguration')
    self.assertNotEqual(one.sslConfiguration().peerVerifyDepth(), 5)
    self.assertNoted(
        one, 'sslConfigurationImplementation', 'QSslConfiguration')
    one.ignoreSslErrors([QSslError(SELF)])
    self.assertEqual(
        [each[0] for each in kind.notes][-1],
        'ignoreSslErrorsImplementation')

  def test_every_way(self) -> None:
    """Data in parts, data of a device, and a way to begin a sealed talk
    before anything is asked."""
    one, request = Asked(), QNetworkRequest(QUrl('hay:/page'))
    many = [self.parts() for _ in range(2)]
    replies = [
        one.put(request, many[0]),
        one.sendCustomRequest(request, QByteArray(b'LIST'), many[1])]
    self.assertEqual([each[0] for each in one.asked],
                     [KIND.PutOperation, KIND.CustomOperation])
    self.assertEqual([each[3] for each in one.asked], [b'', b'LIST'])
    for each in one.asked:
      self.assertIn(b'needle', each[2])
    data = QBuffer()
    data.setData(b'words')
    data.open(QIODevice.OpenModeFlag.ReadOnly)
    replies.append(one.get(request, data))
    self.assertEqual(
        one.asked[-1][:3], (KIND.GetOperation, 'hay:/page', b'words'))
    how = QSslConfiguration.defaultConfiguration()
    how.setPeerVerifyDepth(5)
    one.connectToHostEncrypted('charon.test', 7443, how)
    self.assertEqual(
        one.asked[-1], (KIND.GetOperation,
                        'preconnect-https://charon.test:7443', b'', b'', '',
                        5))
    one.connectToHostEncrypted('charon.test', 7443, how, 'other.test')
    self.assertEqual(one.asked[-1][4:], ('other.test', 5))
    self.until(lambda: all(each.isFinished() for each in replies))

  def test_manager_of_qt(self) -> None:
    """The manager an engine of QML has made for itself."""
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not installed here')
    from cutienator.QtQml import QQmlEngine
    engine = QQmlEngine()
    one = engine.networkAccessManager()
    one.setProxy(NOWHERE)
    self.assertIs(type(one), QNetworkAccessManager)
    schemes = [*one.supportedSchemes()]
    for each in ('data', 'file', 'http'):
      self.assertIn(each, schemes)
    reply = one.createRequest(
        KIND.GetOperation, QNetworkRequest(QUrl('data:,needle')))
    self.until(reply.isFinished)
    self.assertEqual(bytes(reply.readAll()), b'needle')
    self.assertEqual(reply.operation(), KIND.GetOperation)

  def test_store(self) -> None:
    """What is known of who wants to be asked sealed alone lies in a
    folder."""
    one = QNetworkAccessManager()
    self.assertFalse(one.isStrictTransportSecurityStoreEnabled())
    one.enableStrictTransportSecurityStore(True, self.folder)
    self.assertTrue(one.isStrictTransportSecurityStoreEnabled())
    one.enableStrictTransportSecurityStore(False)
    self.assertFalse(one.isStrictTransportSecurityStoreEnabled())

  def assertErrorsTold(self, one: Any, *before: Any) -> None:
    """Asserts that a list of errors comes to who listens."""
    told = []

    def hear(*args: Any) -> None:
      """Notes the errors, and what came before them."""
      told.append(args[:-1] + tuple(each.error() for each in args[-1]))

    one.sslErrors.connect(hear)
    one.sslErrors.emit(*before, [
        QSslError(SELF), QSslError(QSslError.SslError.HostNameMismatch)])
    self.assertEqual(
        told, [before + (SELF, QSslError.SslError.HostNameMismatch)])

  def test_told(self) -> None:
    """A signal comes to who listens with just what was told."""
    reply = Answer(QNetworkRequest(QUrl('hay:a')), b'')
    self.until(reply.isFinished)
    key, who = QSslPreSharedKeyAuthenticator(), QAuthenticator()
    for name, args in (
        ('socketStartedConnecting', ()), ('requestSent', ()),
        ('metaDataChanged', ()), ('errorOccurred', (
            QNetworkReply.NetworkError.TimeoutError,)), ('encrypted', ()),
        ('preSharedKeyAuthenticationRequired', (key,)),
        ('redirected', (QUrl('hay:b'),)), ('redirectAllowed', ()),
        ('uploadProgress', (3, 7)), ('downloadProgress', (7, 9))):
      with self.subTest(name=name):
        self.assertTold(reply, name, *args)
    self.assertErrorsTold(reply)
    manager = QNetworkAccessManager()
    for name, args in (
        ('proxyAuthenticationRequired', (NOWHERE, who)),
        ('authenticationRequired', (reply, who)), ('encrypted', (reply,)),
        ('preSharedKeyAuthenticationRequired', (reply, key))):
      with self.subTest(name=name):
        self.assertTold(manager, name, *args)
    self.assertErrorsTold(manager, reply)
    manager.setAutoDeleteReplies(False)
    self.assertTold(manager, 'finished', reply)
