"""
TestSignedIn signs in by OAuth, the first and the second, against a manager
of a program that answers each request itself: nothing goes out. By hand:
Charon leaves what works on the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
from typing import Any, Dict, List, Optional
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QDateTime
from cutienator.QtCore import QIODevice, QMap, QUrl, QUrlQuery, QVariant
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkRequest

from tests.kept_test import KeptTest
from tests.QtNetwork.test_own_reply import Answer

KIND = QNetworkAccessManager.Operation
GIVEN = {'a': QVariant('1')}


class Manager(QNetworkAccessManager):
  """Answers by the path of what is asked."""

  def __init__(self, answers: Dict[str, bytes]) -> None:
    """Knows the answers."""
    super().__init__()
    self.answers, self.asked = answers, []  # type: Any

  def createRequest(self, kind: QNetworkAccessManager.Operation,
                    request: QNetworkRequest,
                    data: Optional[QIODevice] = None) -> Any:
    """Notes what is asked, and answers it."""
    body = bytes(data.readAll()) if data is not None else b''
    self.asked.append((kind, request.url(),
                       bytes(request.rawHeader('Authorization')), body))
    path = request.url().path()
    reply = Answer(request, self.answers.get(path, b''), kind)
    kindOf = b'json' if path.endswith('token') else b'x-www-form-urlencoded'
    reply.setRawHeader(b'Content-Type', b'application/' + kindOf)
    return reply


def queryOf(url: QUrl) -> Dict[str, str]:
  """Gives the words behind the '?' of an address."""
  return {pair[0]: pair[1] for pair in QUrlQuery(url).queryItems()}


class TestSignedIn(KeptTest):
  """QAbstractOAuth, QAbstractOAuth2 and QOAuth1."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    if 'QtNetworkAuth' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetworkAuth is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def askEach(self, one: Any, manager: Manager) -> List[Any]:
    """Asks in each way there is, with one word more."""
    more, page = QMap[str, QVariant](GIVEN), QUrl('hay:/page')
    replies = [getattr(one, name)(page, more) for name in (
        'head', 'get', 'post', 'put', 'deleteResource')]
    self.assertEqual([each[0] for each in manager.asked], [
        KIND.HeadOperation, KIND.GetOperation, KIND.PostOperation,
        KIND.PutOperation, KIND.DeleteOperation])
    self.until(lambda: all(each.isFinished() for each in replies))
    return manager.asked

  def second(self, **answers: Any) -> Any:
    """Gives a flow of OAuth 2, and its manager."""
    from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow
    from cutienator.QtNetworkAuth import QOAuthOobReplyHandler
    one = QOAuth2AuthorizationCodeFlow()
    one.manager = Manager({
        '/' + name: json.dumps(answer).encode()
        for name, answer in answers.items()})
    one.handler = QOAuthOobReplyHandler()
    one.setNetworkAccessManager(one.manager)
    one.setReplyHandler(one.handler)
    one.setClientIdentifier('me')
    one.setAuthorizationUrl(QUrl('hay:/sign'))
    one.setTokenUrl(QUrl('hay:/token'))
    return one

  def test_asked_with_a_token(self) -> None:
    """Each request carries the token."""
    one = self.second()
    self.assertIs(one.networkAccessManager(), one.manager)
    one.setToken('secret')
    for kind, url, header, body in self.askEach(one, one.manager):
      self.assertEqual(header, b'Bearer secret')
      if kind in (KIND.PostOperation, KIND.PutOperation):
        self.assertIn(b'a', body)
      else:
        self.assertEqual(queryOf(url), {'a': '1'})
    data = QByteArray(b'whole')
    one.post(QUrl('hay:/page'), data)
    one.put(QUrl('hay:/page'), data)
    self.assertEqual([each[3] for each in one.manager.asked[-2:]],
                     [b'whole'] * 2)
    url = one.createAuthenticatedUrl(
        QUrl('hay:/page'), QMap[str, QVariant](GIVEN))
    self.assertEqual(queryOf(url), {'a': '1', 'access_token': 'secret'})
    request = QNetworkRequest(QUrl('hay:/page'))
    one.prepareRequest(request, QByteArray(b'GET'))
    self.assertEqual(
        bytes(request.rawHeader('Authorization')), b'Bearer secret')

  def test_settings(self) -> None:
    """What is kept, and told."""
    from cutienator.QtCore import QSet
    from cutienator.QtNetwork import QSslConfiguration
    from cutienator.QtNetworkAuth import QAbstractOAuth, QAbstractOAuth2
    one, kinds = self.second(), QAbstractOAuth.ContentType
    self.assertKept(one, 'contentType', kinds.Json,
                    kinds.WwwFormUrlEncoded)
    self.assertKept(one, 'clientIdentifierSharedKey', 'key', '')
    self.assertKept(one, 'state', 'given', 'other')
    self.assertKept(one, 'refreshToken', 'again', '')
    self.assertKept(one, 'userAgent', 'charon', 'other')
    self.assertKept(one, 'autoRefresh', True, False)
    self.assertKept(one, 'nonce', 'once', '')
    self.assertKept(one, 'nonceMode', QAbstractOAuth2.NonceMode.Enabled,
                    QAbstractOAuth2.NonceMode.Automatic)
    self.assertKept(one, 'tokenUrl', QUrl('hay:/other'), QUrl('hay:/token'))
    told = []
    one.requestedScopeTokensChanged.connect(
        lambda tokens: told.append(sorted(bytes(each) for each in tokens)))
    one.setRequestedScopeTokens(
        QSet[QByteArray]([QByteArray(b'read'), QByteArray(b'write')]))
    self.assertEqual(told, [[b'read', b'write']])
    one.setSslConfiguration(QSslConfiguration.defaultConfiguration())
    self.assertIsInstance(one.sslConfiguration(), QSslConfiguration)
    self.assertEqual(one.responseType(), 'code')
    self.assertEqual(one.status(), QAbstractOAuth.Status.NotAuthenticated)
    word = QAbstractOAuth.generateRandomString(12)
    self.assertEqual(len(bytes(word)), 12)

  def test_second(self) -> None:
    """The whole way of OAuth 2, and the token made new."""
    from cutienator.QtNetworkAuth import QAbstractOAuth
    states = QAbstractOAuth.Status
    one, browser, seen, granted = self.second(token={
        'access_token': 'new', 'token_type': 'bearer', 'expires_in': 3600,
        'refresh_token': 'again', 'scope': 'read write', 'own': 'more'}), (
            []), [], []
    one.authorizeWithBrowser.connect(browser.append)
    one.statusChanged.connect(seen.append)
    one.granted.connect(lambda: granted.append(1))
    one.grant()
    self.assertEqual(len(browser), 1)
    words = queryOf(browser[0])
    self.assertEqual((words['client_id'], words['response_type']),
                     ('me', 'code'))
    self.assertEqual(words['state'], one.state())
    one.handler.callbackReceived.emit(QMap[str, QVariant]({
        'code': QVariant('c0de'), 'state': QVariant(one.state())}))
    self.until(lambda: granted)
    self.assertEqual(one.token(), 'new')
    self.assertEqual(one.refreshToken(), 'again')
    self.assertEqual(one.status(), states.Granted)
    self.assertEqual(seen[-1], states.Granted)
    left = QDateTime.currentDateTime().secsTo(one.expirationAt())
    self.assertTrue(3500 < left <= 3600, left)
    self.assertEqual(
        sorted(bytes(each) for each in one.grantedScopeTokens()),
        [b'read', b'write'])
    self.assertEqual(one.extraTokens()['own'].value(), 'more')
    self.assertIn(b'code=c0de', one.manager.asked[0][3])
    del granted[:]
    one.setToken('old')
    one.refreshTokens()
    self.assertEqual(one.status(), states.RefreshingToken)
    self.until(lambda: one.token() == 'new')
    self.assertIn(b'grant_type=refresh_token', one.manager.asked[1][3])

  def test_refused(self) -> None:
    """What the server says where it does not let one in."""
    one, said = self.second(), []
    one.serverReportedErrorOccurred.connect(
        lambda error, words, url: said.append((error, words, url)))
    one.grant()
    one.handler.callbackReceived.emit(QMap[str, QVariant]({
        'error': QVariant('access_denied'),
        'error_description': QVariant('not you'),
        'error_uri': QVariant('hay:/why')}))
    self.assertEqual(
        said, [('access_denied', 'not you', QUrl('hay:/why'))])

  def test_first(self) -> None:
    """The whole way of OAuth 1."""
    from cutienator.QtNetworkAuth import QAbstractOAuth, QOAuth1
    from cutienator.QtNetworkAuth import QOAuthOobReplyHandler
    manager = Manager({
        '/temporary': b'oauth_token=t&oauth_token_secret=s'
                      b'&oauth_callback_confirmed=true',
        '/final': b'oauth_token=T&oauth_token_secret=S'})
    one, handler = QOAuth1('me', 'mine', manager), QOAuthOobReplyHandler()
    one.setReplyHandler(handler)
    self.assertEqual(one.clientCredentials(), ('me', 'mine'))
    self.assertIs(one.networkAccessManager(), manager)
    one.setTemporaryCredentialsUrl(QUrl('hay:/temporary'))
    one.setTokenCredentialsUrl(QUrl('hay:/final'))
    one.setAuthorizationUrl(QUrl('hay:/sign'))
    browser, granted = [], []
    one.authorizeWithBrowser.connect(browser.append)
    one.granted.connect(lambda: granted.append(1))
    one.grant()
    self.until(lambda: browser)
    self.assertEqual(queryOf(browser[0])['oauth_token'], 't')
    self.assertTrue(manager.asked[0][2].startswith(b'OAuth '))
    one.continueGrantWithVerifier('verified')
    self.until(lambda: granted)
    self.assertIn(b'oauth_verifier="verified"', manager.asked[1][2])
    self.assertEqual(one.tokenCredentials(), ('T', 'S'))
    self.assertEqual(one.status(), QAbstractOAuth.Status.Granted)
    del manager.asked[:]
    for _, url, header, _ in self.askEach(one, manager):
      self.assertTrue(header.startswith(b'OAuth '), header)
      self.assertIn(b'oauth_token="T"', header)
      self.assertIn(b'oauth_signature=', header)

  def test_first_in_parts(self) -> None:
    """What a program can make itself."""
    from cutienator.QtNetworkAuth import QOAuth1
    one = QOAuth1('me', 'mine', None)
    self.assertNotEqual(QOAuth1.nonce(), QOAuth1.nonce())
    header = QOAuth1.generateAuthorizationHeader(
        QMap[str, QVariant]({'a': QVariant('1'), 'b': QVariant('2 3')}))
    self.assertEqual(bytes(header), b'OAuth a="1",b="2%203"')
    kinds = QOAuth1.SignatureMethod
    self.assertKept(one, 'signatureMethod', kinds.PlainText, kinds.Hmac_Sha1)
    request = QNetworkRequest(QUrl('hay:/page'))
    one.setup(request, QMap[str, QVariant](GIVEN), KIND.GetOperation)
    self.assertIn(b'oauth_consumer_key="me"',
                  bytes(request.rawHeader('Authorization')))
    request = QNetworkRequest(QUrl('hay:/page'))
    one.setup(request, QMap[str, QVariant](GIVEN), QByteArray(b'LIST'))
    self.assertIn(b'oauth_signature=',
                  bytes(request.rawHeader('Authorization')))
    request = QNetworkRequest(QUrl('hay:/page'))
    one.prepareRequest(request, QByteArray(b'GET'))
    self.assertTrue(
        bytes(request.rawHeader('Authorization')).startswith(b'OAuth '))
