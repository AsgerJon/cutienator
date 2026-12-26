"""
TestFlowsOfAProgram has a program write a way to sign in, and who takes the
answers, and has a server that is a manager in this program give leave to a
device without a browser: nothing goes out. By hand: Charon leaves what works
on the network to it, and has no manager to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
from typing import Any, Dict, List, Optional
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QDateTime
from cutienator.QtCore import QEvent, QIODevice, QMap, QMultiMap, QObject
from cutienator.QtCore import QSet, QTimerEvent, QUrl, QVariant
from cutienator.QtNetwork import QHostAddress, QHttpMultiPart, QHttpPart
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkRequest
from cutienator.QtNetwork import QSslConfiguration
from cutienator.occult import Rituals

from tests.QtNetwork.test_own_reply import Answer
from tests.QtNetworkAuth.test_signed_in import queryOf
from tests.noted_test import NotedTest

if 'QtNetworkAuth' not in Rituals.getInstalledParts():
  raise SkipTest('QtNetworkAuth is not installed here')

from cutienator.QtNetworkAuth import QAbstractOAuth, QAbstractOAuth2
from cutienator.QtNetworkAuth import QAbstractOAuthReplyHandler, QOAuth1
from cutienator.QtNetworkAuth import QOAuth1Signature
from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow
from cutienator.QtNetworkAuth import QOAuth2DeviceAuthorizationFlow
from cutienator.QtNetworkAuth import QOAuthHttpServerReplyHandler
from cutienator.QtNetworkAuth import QOAuthOobReplyHandler
from cutienator.QtNetworkAuth import QOAuthUriSchemeReplyHandler

KIND = QNetworkAccessManager.Operation
STATUS = QAbstractOAuth.Status
WRONG = QAbstractOAuth.Error
HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)


class Server(QNetworkAccessManager):
  """Answers by the path of what is asked, always in JSON."""

  def __init__(self, **answers: Any) -> None:
    """Knows the answers."""
    super().__init__()
    self.answers, self.asked = answers, []  # type: Any

  def createRequest(self, kind: QNetworkAccessManager.Operation,
                    request: QNetworkRequest,
                    data: Optional[QIODevice] = None) -> Any:
    """Notes what is asked, and answers it."""
    body = bytes(data.readAll()) if data is not None else b''
    name = request.url().path().strip('/')
    self.asked.append((kind, name, body))
    reply = Answer(
        request, json.dumps(self.answers.get(name, {})).encode(), kind)
    reply.setRawHeader(b'Content-Type', b'application/json')
    return reply


Base = NotedTest.noting(QAbstractOAuth2, 'post', 'put',
                        'resourceOwnerAuthorization', 'prepareRequest')


class Own(Base):
  """A way to sign in that has the token at once."""

  def grant(self) -> None:
    """Takes it from nowhere."""
    self.setToken('mine')
    self.setStatus(STATUS.Granted)


class Taker(QAbstractOAuthReplyHandler):
  """Takes the answers itself."""

  def __init__(self, parent: Optional[QObject] = None) -> None:
    """None has come yet."""
    super().__init__(parent)
    self.replies = []  # type: List[Any]

  def callback(self) -> str:
    """Where one is to come back to."""
    return 'charon:/back'

  def networkReplyFinished(self, reply: Any) -> None:
    """Reads it as the words of a token."""
    self.replies.append(reply)
    self.tokensReceived.emit(QMap[str, QVariant](
        {name: QVariant(value)
         for name, value in json.loads(bytes(reply.readAll())).items()}))


class TestFlowsOfAProgram(NotedTest):
  """QAbstractOAuth2, QAbstractOAuth, the flows and the handlers."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def flow(self, **answers: Any) -> QOAuth2AuthorizationCodeFlow:
    """Gives a flow that has a server and a taker of this program."""
    server, taker = Server(**answers), Taker()
    one = QOAuth2AuthorizationCodeFlow(
        'me', QUrl('hay:/sign'), QUrl('hay:/token'), server)
    one.setReplyHandler(taker)
    one.server, one.taker = server, taker
    return one

  def test_made(self) -> None:
    """Each way to make one keeps what it was handed."""
    server, parent = Server(), QObject()
    one = Own(server, parent)
    self.assertIs(one.networkAccessManager(), server)
    self.assertIs(one.parent(), parent)
    two = Own(parent)
    self.assertIsNone(two.networkAccessManager())
    self.assertIs(two.parent(), parent)
    kind, sign, token = (QOAuth2AuthorizationCodeFlow, QUrl('hay:/sign'),
                         QUrl('hay:/token'))
    for args, wanted in (((server,), ('', QUrl(), QUrl())),
                         (('me', server), ('me', QUrl(), QUrl())),
                         ((sign, token, server), ('', sign, token)),
                         (('me', sign, token, server), ('me', sign, token))):
      with self.subTest(args=len(args)):
        flow = kind(*args, parent)
        self.assertIs(flow.networkAccessManager(), server)
        self.assertIs(flow.parent(), parent)
        self.assertEqual((flow.clientIdentifier(), flow.authorizationUrl(),
                          flow.tokenUrl()), wanted)
    self.assertIs(QOAuth1(server, parent).networkAccessManager(), server)

  def test_granted_by_itself(self) -> None:
    """A program that has its own way to a token."""
    one, states, granted = Own(), [], []
    one.statusChanged.connect(states.append)
    one.tokenChanged.connect(granted.append)
    one.grant()
    self.assertEqual((one.token(), one.status()), ('mine', STATUS.Granted))
    self.assertEqual((states, granted), ([STATUS.Granted], ['mine']))
    one.setStatus(STATUS.Granted)
    one.setStatus(STATUS.NotAuthenticated)
    self.assertEqual(states, [STATUS.Granted, STATUS.NotAuthenticated])
    #  It has no way to make the token new, and says nothing of it.
    one.setRefreshToken('again')
    one.refreshTokensImplementation()
    self.assertEqual(one.status(), STATUS.NotAuthenticated)

  def test_settings(self) -> None:
    """What only a class of a program sets, or what is of old."""
    one = Own()
    self.assertKept(one, 'responseType', 'code', 'token')
    self.assertKept(one, 'refreshLeadTime', 30, 0)
    one.setRefreshLeadTime(-5)
    self.assertEqual(one.refreshLeadTime(), 0)
    told = []
    one.requestedScopeTokensChanged.connect(
        lambda tokens: told.append(sorted(bytes(each) for each in tokens)))
    self.assertKept(one, 'scope', 'read write', 'read')
    self.assertEqual(told, [[b'read', b'write'], [b'read']])
    taker = Taker()
    one.setReplyHandler(taker)
    self.assertEqual(one.callback(), 'charon:/back')

  def test_told(self) -> None:
    """A signal comes to who listens with just what was told."""
    one, page = Own(), QUrl('hay:/page')
    words = QMap[str, QVariant]({'a': QVariant('1')})
    tokens = QSet[QByteArray]([QByteArray(b'read')])
    reply = Answer(QNetworkRequest(page), b'')
    for name, args in (
        ('scopeChanged', ('read',)),
        ('grantedScopeTokensChanged', (tokens,)),
        ('requestedScopeTokensChanged', (tokens,)),
        ('userAgentChanged', ('hay',)), ('responseTypeChanged', ('code',)),
        ('clientIdentifierSharedKeyChanged', ('key',)),
        ('stateChanged', ('here',)),
        ('expirationAtChanged', (QDateTime.fromSecsSinceEpoch(99),)),
        ('refreshTokenChanged', ('again',)),
        ('accessTokenAboutToExpire', ()), ('refreshLeadTimeChanged', (7,)),
        ('autoRefreshChanged', (True,)),
        ('nonceModeChanged', (QAbstractOAuth2.NonceMode.Enabled,)),
        ('nonceChanged', ('once',)), ('idTokenChanged', ('id',)),
        ('tokenUrlChanged', (page,)),
        ('sslConfigurationChanged', (
            QSslConfiguration.defaultConfiguration(),)),
        ('error', ('no', 'not you', page)),
        ('serverReportedErrorOccurred', ('no', 'not you', page)),
        ('authorizationCallbackReceived', (words,)),
        ('clientIdentifierChanged', ('me',)), ('tokenChanged', ('t',)),
        ('statusChanged', (STATUS.Granted,)),
        ('authorizationUrlChanged', (page,)),
        ('extraTokensChanged', (words,)),
        ('contentTypeChanged', (QAbstractOAuth.ContentType.Json,)),
        ('authorizeWithBrowser', (page,)), ('granted', ()),
        ('finished', (reply,)), ('replyDataReceived', (QByteArray(b'x'),))):
      with self.subTest(name=name):
        self.assertTold(one, name, *args)

  def parts(self) -> QHttpMultiPart:
    """Gives data in parts: one, with a word in it."""
    many, part = QHttpMultiPart(
        QHttpMultiPart.ContentType.FormDataType), QHttpPart()
    part.setBody(QByteArray(b'needle'))
    many.append(part)
    return many

  def test_sent_in_parts(self) -> None:
    """Data in parts goes out with the token, as the program hands it on."""
    server = Server()
    one, page = Own(server), QUrl('hay:/page')
    one.setToken('secret')
    many, more, told = self.parts(), self.parts(), []
    one.finished.connect(told.append)
    replies = [one.post(page, many), one.put(page, more)]
    for name in ('post', 'put'):
      self.assertNoted(
          one, name, 'hay:/page', 'QHttpMultiPart', gives='Answer')
    self.assertEqual([each[0] for each in server.asked],
                     [KIND.PostOperation, KIND.PutOperation])
    for each in server.asked:
      self.assertIn(b'needle', each[2])
    for each in replies:
      self.assertEqual(
          bytes(each.request().rawHeader('Authorization')), b'Bearer secret')
    self.until(lambda: len(told) == 2)
    self.assertEqual(told, replies)

  def test_address_for_a_browser(self) -> None:
    """The words go behind the address, and to who shows it."""
    shown, sign = [], QUrl('hay:/sign')
    words = QMultiMap[str, QVariant](
        [('a', QVariant('1')), ('b', QVariant('2'))])
    one = Own()
    one.authorizeWithBrowser.connect(shown.append)
    one.resourceOwnerAuthorization(sign, words)
    self.assertEqual(len(shown), 1)
    self.assertEqual(shown[0].path(), '/sign')
    self.assertEqual(queryOf(shown[0]), {'a': '1', 'b': '2'})
    #  The flow with a code goes nowhere but to the address it has, and
    #  adds what the server is to know.
    one, taker = self.noting(
        QOAuth2AuthorizationCodeFlow, 'resourceOwnerAuthorization')(), (
            Taker())
    one.setReplyHandler(taker)
    one.setClientIdentifier('me')
    one.setAuthorizationUrl(sign)
    del shown[:]
    one.authorizeWithBrowser.connect(shown.append)
    one.resourceOwnerAuthorization(QUrl('hay:/other'), words)
    self.assertEqual(shown, [])
    one.resourceOwnerAuthorization(sign, words)
    self.assertEqual(len(shown), 1)
    self.assertEqual(shown[0].path(), '/sign')
    found = queryOf(shown[0])
    self.assertEqual((found['a'], found['b'], found['client_id'],
                      found['redirect_uri']),
                     ('1', '2', 'me', 'charon:/back'))

  def test_code_for_a_token(self) -> None:
    """Each step of the flow, taken by itself."""
    one = self.flow(token={'access_token': 'new', 'refresh_token': 'more'})
    one.setState('here')
    url = one.buildAuthenticateUrl(
        QMultiMap[str, QVariant]([('own', QVariant('word'))]))
    self.assertEqual(url.path(), '/sign')
    words = queryOf(url)
    self.assertEqual(
        (words['own'], words['client_id'], words['state'],
         words['response_type'], words['redirect_uri']),
        ('word', 'me', 'here', 'code', 'charon:/back'))
    one.requestAccessToken('c0de')
    self.assertEqual(one.server.asked[-1][:2], (
        KIND.PostOperation, 'token'))
    self.assertIn(b'code=c0de', one.server.asked[-1][2])
    self.until(lambda: one.token() == 'new')
    self.assertEqual(len(one.taker.replies), 1)
    self.assertEqual(one.status(), STATUS.Granted)
    for name in ('refreshAccessToken', 'refreshTokensImplementation'):
      with self.subTest(name=name):
        one.setToken('old')
        getattr(one, name)()
        self.assertEqual(one.status(), STATUS.RefreshingToken)
        self.assertIn(b'refresh_token=more', one.server.asked[-1][2])
        self.until(lambda: one.token() == 'new')
        self.until(lambda: one.status() == STATUS.Granted)

  def test_device(self) -> None:
    """A device shows a word that a person types elsewhere, and asks again
    and again whether that was done."""
    server = Server(
        sign={'device_code': 'dev', 'user_code': 'WORD',
              'verification_uri': 'hay:/type', 'expires_in': 600,
              'verification_uri_complete': 'hay:/type?word=WORD',
              'interval': 1},
        token={'access_token': 'new', 'token_type': 'bearer',
               'refresh_token': 'more'})
    kind = self.noting(QOAuth2DeviceAuthorizationFlow, 'event')
    one, failed, asked, polled, granted = kind(server, None), [], [], [], []
    one.requestFailed.connect(failed.append)
    one.authorizeWithUserCode.connect(
        lambda url, word, whole: asked.append((url, word, whole)))
    one.pollingChanged.connect(polled.append)
    one.granted.connect(lambda: granted.append(1))
    self.assertFalse(one.isPolling())
    self.assertFalse(one.startTokenPolling())
    self.assertEqual(failed, [WRONG.ClientError])
    one.setClientIdentifier('me')
    one.setAuthorizationUrl(QUrl('hay:/sign'))
    one.setTokenUrl(QUrl('hay:/token'))
    one.grant()
    self.until(lambda: asked)
    word, whole = QUrl('hay:/type'), QUrl('hay:/type?word=WORD')
    self.assertEqual(asked, [(word, 'WORD', whole)])
    self.assertEqual(one.userCode(), 'WORD')
    self.assertEqual(one.verificationUrl(), word)
    self.assertEqual(one.completeVerificationUrl(), whole)
    left = QDateTime.currentDateTime().secsTo(one.userCodeExpirationAt())
    self.assertTrue(500 < left <= 600, left)
    self.assertTrue(one.isPolling())
    one.stopTokenPolling()
    self.assertFalse(one.isPolling())
    self.assertTrue(one.startTokenPolling())
    self.assertEqual(polled, [True, False, True])
    self.until(lambda: granted)
    self.assertFalse(one.isPolling())
    self.assertEqual((one.token(), one.refreshToken()), ('new', 'more'))
    self.assertIn(b'device_code=dev', server.asked[1][2])
    one.setToken('old')
    one.refreshTokensImplementation()
    self.assertEqual(one.status(), STATUS.RefreshingToken)
    self.until(lambda: one.token() == 'new')
    self.assertIn(b'refresh_token=more', server.asked[-1][2])
    #  Of the events that come to it Qt takes one of a timer.
    for event, taken in ((QTimerEvent(12345), True),
                         (QEvent(QEvent.Type.Show), False)):
      self.assertIs(QCoreApplication.sendEvent(one, event), taken)
      self.assertNoted(one, 'event', type(event).__name__, gives=taken)

  def test_first_step_of_the_first(self) -> None:
    """OAuth 1 asks for a word to begin with, in the way it is told."""
    server, done = Server(), []
    one = QOAuth1('me', 'mine', server)
    taker = Taker()
    one.setReplyHandler(taker)
    one.finished.connect(done.append)
    for kind in (KIND.PostOperation, KIND.GetOperation):
      reply = one.requestTemporaryCredentials(
          kind, QUrl('hay:/temporary'),
          QMap[str, QVariant]({'a': QVariant('1')}))
      self.assertIsInstance(reply, Answer)
      self.assertEqual(server.asked[-1][:2], (kind, 'temporary'))
      header = bytes(reply.request().rawHeader('Authorization'))
      self.assertIn(b'oauth_callback="charon', header)
      self.assertIn(b'oauth_consumer_key="me"', header)
      self.until(reply.isFinished)

  def test_come_back_by_an_address(self) -> None:
    """A program is called with an address of its own scheme."""
    kind = self.noting(QOAuthUriSchemeReplyHandler, 'callback')
    one, heard = kind(QUrl('charon.test://back?x=1')), []
    self.assertEqual(one.callback(), 'charon.test://back?x=1')
    flow = QOAuth2AuthorizationCodeFlow()
    flow.setReplyHandler(one)
    self.assertEqual(flow.callback(), 'charon.test://back?x=1')
    self.assertEqual(len(kind.notes), 2)
    one.callbackReceived.connect(
        lambda words: heard.append(
            {name: words[name].value() for name in words}))
    #  Made with an address it listens at once.
    self.assertTrue(one.isListening())
    one.close()
    self.assertFalse(one.isListening())
    self.assertTrue(one.listen())
    self.assertTrue(one.isListening())
    self.assertFalse(one.handleAuthorizationRedirect(
        QUrl('charon.test://other?code=c')))
    self.assertEqual(heard, [])
    self.assertTrue(one.handleAuthorizationRedirect(
        QUrl('charon.test://back?x=1&code=c')))
    self.assertEqual(heard, [{'code': 'c', 'x': '1'}])
    one.close()
    self.assertFalse(one.isListening())
    self.assertFalse(QOAuthUriSchemeReplyHandler().listen())

  def test_listens(self) -> None:
    """Who takes the answers at a port of this machine."""
    one = QOAuthHttpServerReplyHandler()
    one.close()
    self.assertFalse(one.isListening())
    self.assertTrue(one.listen(HERE, 0))
    self.assertTrue(one.isListening())
    port = one.port()
    self.assertGreater(port, 0)
    self.assertEqual(one.callback(), 'http://127.0.0.1:%d/' % port)
    one.close()
    self.assertFalse(one.isListening())
    #  Without a certificate nothing can be sealed, and it does not begin.
    self.assertFalse(one.listen(QSslConfiguration(), HERE, 0))
    self.assertFalse(one.isListening())

  def test_words_of_an_answer(self) -> None:
    """The words of a token are taken out of an answer, or what is wrong."""
    one = self.noting(QOAuthOobReplyHandler, 'networkReplyFinished')()
    heard, wrong, data = [], [], []
    one.tokensReceived.connect(
        lambda words: heard.append(
            {name: words[name].value() for name in words}))
    one.tokenRequestErrorOccurred.connect(
        lambda error, words: wrong.append(error))
    one.replyDataReceived.connect(lambda each: data.append(bytes(each)))
    for kind, words, wanted in (
        (b'application/json', b'{"access_token": "a", "n": 3}',
         {'access_token': 'a', 'n': 3}),
        (b'application/x-www-form-urlencoded', b'access_token=b&n=4',
         {'access_token': 'b', 'n': '4'})):
      reply = Answer(QNetworkRequest(QUrl('hay:/token')), words)
      reply.setRawHeader(b'Content-Type', kind)
      one.networkReplyFinished(reply)
      self.assertEqual((heard.pop(), data.pop()), (wanted, words))
    one.networkReplyFinished(
        Answer(QNetworkRequest(QUrl('hay:/token')), b'{}'))
    self.assertEqual((heard, wrong), ([], [WRONG.ServerError]))

  def test_signature(self) -> None:
    """Made of the address, the two secrets and all the words."""
    url, method = QUrl('hay:/page'), QOAuth1Signature.HttpRequestMethod
    words = QMultiMap[str, QVariant]([('a', QVariant('1'))])
    one = QOAuth1Signature(url, 'key', 'secret', method.Get, words)
    self.assertEqual((one.url(), one.clientSharedKey(), one.tokenSecret(),
                      one.httpRequestMethod()),
                     (url, 'key', 'secret', method.Get))
    self.assertEqual(self.said(one), {'a': '1'})
    before = bytes(one.hmacSha1())
    one.setParameters(QMultiMap[str, QVariant](
        [('b', QVariant('2')), ('c', QVariant('3'))]))
    self.assertEqual(self.said(one), {'b': '2', 'c': '3'})
    self.assertEqual(sorted(one.keys()), ['b', 'c'])
    self.assertNotEqual(bytes(one.hmacSha1()), before)
    one.setParameters(words)
    self.assertEqual(bytes(one.hmacSha1()), before)

  @staticmethod
  def said(one: QOAuth1Signature) -> Dict[str, Any]:
    """Gives the words of a signature."""
    found = one.parameters()
    return {name: found.value(name).value() for name in found.keys()}
