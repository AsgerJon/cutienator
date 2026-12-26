"""
TestRequestsOfFlows asks the ways to sign in for each kind of request, on
objects that pass for such as Qt made. A manager of this program takes every
request and answers it: nothing goes out. By hand: Charon leaves what works
on the network to it, and has no manager to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import hashlib
import hmac
import re
from typing import Any, Dict, List, Tuple
from unittest import SkipTest
from urllib.parse import quote, unquote

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QMap
from cutienator.QtCore import QMultiMap, QTimerEvent, QUrl, QVariant
from cutienator.QtNetwork import QHostAddress, QHttpMultiPart, QHttpPart
from cutienator.QtNetwork import QNetworkAccessManager, QNetworkRequest
from cutienator.occult import Rituals

from tests.QtNetwork.test_own_reply import Answer
from tests.QtNetworkAuth.test_flows_of_a_program import Server
from tests.QtNetworkAuth.test_signed_in import queryOf
from tests.asked_through_qt import AskedThroughQt
from tests.charon_test import CharonTest

if 'QtNetworkAuth' not in Rituals.getInstalledParts():
  raise SkipTest('QtNetworkAuth is not installed here')

from cutienator.QtNetworkAuth import QAbstractOAuth, QAbstractOAuth2
from cutienator.QtNetworkAuth import QAbstractOAuthReplyHandler, QOAuth1
from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow
from cutienator.QtNetworkAuth import QOAuth2DeviceAuthorizationFlow
from cutienator.QtNetworkAuth import QOAuthHttpServerReplyHandler
from cutienator.QtNetworkAuth import QOAuthOobReplyHandler
from cutienator.QtNetworkAuth import QOAuthUriSchemeReplyHandler

KIND = QNetworkAccessManager.Operation
STATUS = QAbstractOAuth.Status
PAGE = QUrl('hay://stack.test/page')
#  Each way to ask, what it is for the manager, and its name in a request.
WAYS = (
    ('head', KIND.HeadOperation, 'HEAD'), ('get', KIND.GetOperation, 'GET'),
    ('post', KIND.PostOperation, 'POST'), ('put', KIND.PutOperation, 'PUT'),
    ('deleteResource', KIND.DeleteOperation, 'DELETE'))


def wordsOf(**words: str) -> QMap:
  """Gives words as Qt takes them."""
  return QMap[str, QVariant](
      {name: QVariant(word) for name, word in words.items()})


def signedWith(reply: Any) -> Dict[str, str]:
  """Gives what stands in the line of a request that says who asks."""
  line = bytes(reply.request().rawHeader('Authorization')).decode()
  return {name: unquote(word)
          for name, word in re.findall(r'(\w+)="([^"]*)"', line)}


def signature(verb: str, words: Dict[str, str], keys: Tuple[str, str]
              ) -> str:
  """Gives what a request is signed with by RFC 5849, section 3.4.2: made of
  the kind, the address and all the words in their order."""
  pairs = sorted((quote(name, safe='~'), quote(word, safe='~'))
                 for name, word in words.items())
  text = '&'.join(quote(each, safe='~') for each in (
      verb, PAGE.toString(), '&'.join('%s=%s' % pair for pair in pairs)))
  key = '&'.join(quote(each, safe='~') for each in keys)
  made = hmac.new(key.encode(), text.encode(), hashlib.sha1).digest()
  return base64.b64encode(made).decode()


class TestRequestsOfFlows(AskedThroughQt, CharonTest):
  """QAbstractOAuth, QAbstractOAuth2, QOAuth1, the flows and the handlers."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def first(self) -> Tuple[QOAuth1, Server]:
    """Gives OAuth 1 with its keys, and the manager it asks."""
    server = Server()
    one = QOAuth1('me', 'mine', server)
    self.takeForQts(one)
    one.setTokenCredentials('token', 'secret')
    return one, server

  def second(self) -> Tuple[QOAuth2AuthorizationCodeFlow, Server]:
    """Gives OAuth 2 with a token, and the manager it asks."""
    server = Server()
    one = QOAuth2AuthorizationCodeFlow('me', server)
    self.takeForQts(one)
    one.setToken('needle')
    one.setUserAgent('charon')
    return one, server

  def assertSigned(self, reply: Any, verb: str, **more: str) -> None:
    """Asserts that a request is signed as the specification has it."""
    found = signedWith(reply)
    sign = found.pop('oauth_signature')
    self.assertEqual(
        (found['oauth_consumer_key'], found['oauth_token'],
         found['oauth_signature_method'], found['oauth_version']),
        ('me', 'token', 'HMAC-SHA1', '1.0'))
    found = {name: word for name, word in found.items()
             if name.startswith('oauth_')}
    found.update(more)
    self.assertEqual(sign, signature(verb, found, ('mine', 'secret')))

  def test_first(self) -> None:
    """Each request of OAuth 1 is signed, by its own name and by that of
    the class that only names the function."""
    for base in (QOAuth1, QAbstractOAuth):
      for name, kind, verb in WAYS:
        with self.subTest(base=base.__name__, name=name):
          (one, server), told = self.first(), []
          one.finished.connect(told.append)
          reply = getattr(base, name)(one, PAGE, wordsOf(a='1', b='x y'))
          self.assertEqual(reply.request().url().path(), '/page')
          self.assertEqual(server.asked[0][:2], (kind, 'page'))
          self.assertSigned(reply, verb, a='1', b='x y')
          self.until(reply.isFinished)
          #  Of the end of a 'head' Qt does not tell here; of all others.
          self.until(lambda: told or name == 'head')
          self.assertEqual(told, [] if name == 'head' else [reply])
          body = server.asked[0][2]
          if name in ('post', 'put'):
            self.assertEqual(sorted(re.split(b'&', body)),
                             [b'a=1', b'b=x%20y'])
          else:
            self.assertEqual(body, b'')

  def test_second(self) -> None:
    """Each request of OAuth 2 has the token before it; the words go behind
    the address, or into what is sent."""
    for base in (QAbstractOAuth2, QAbstractOAuth):
      for name, kind, _ in WAYS:
        with self.subTest(base=base.__name__, name=name):
          (one, server), told = self.second(), []
          one.finished.connect(told.append)
          reply = getattr(base, name)(one, PAGE, wordsOf(a='1', b='2'))
          self.assertEqual(server.asked[0][:2], (kind, 'page'))
          request = reply.request()
          self.assertEqual(
              bytes(request.rawHeader('Authorization')), b'Bearer needle')
          self.assertEqual(bytes(request.rawHeader('User-Agent')), b'charon')
          sent = name in ('post', 'put')
          self.assertEqual(queryOf(request.url()),
                           {} if sent else {'a': '1', 'b': '2'})
          self.assertEqual(
              server.asked[0][2], b'a=1&b=2' if sent else b'')
          self.until(lambda: told)
          self.assertEqual(told, [reply])

  def test_second_with_data(self) -> None:
    """Data, and data in parts, goes out as it is."""
    for name, kind, _ in WAYS[2:4]:
      with self.subTest(name=name):
        one, server = self.second()
        ask = getattr(QAbstractOAuth2, name)
        ask(one, PAGE, QByteArray(b'straw & hay'))
        self.assertEqual(server.asked, [(kind, 'page', b'straw & hay')])
        many, part = QHttpMultiPart(
            QHttpMultiPart.ContentType.FormDataType), QHttpPart()
        part.setBody(QByteArray(b'in a part'))
        many.append(part)
        reply = ask(one, PAGE, many)
        self.assertEqual(server.asked[1][:2], (kind, 'page'))
        self.assertIn(b'\r\n\r\nin a part\r\n--', server.asked[1][2])
        self.assertEqual(bytes(reply.request().rawHeader('Authorization')),
                         b'Bearer needle')

  def test_address_with_the_token(self) -> None:
    """The token goes behind an address; without one there is none."""
    one, _ = self.second()
    found = one.createAuthenticatedUrl(
        QUrl('hay:/page?z=0'), wordsOf(a='1'))
    self.assertEqual(queryOf(found),
                     {'z': '0', 'access_token': 'needle', 'a': '1'})
    self.assertEqual(found.path(), '/page')
    self.assertEqual(
        queryOf(one.createAuthenticatedUrl(PAGE)),
        {'access_token': 'needle'})
    one.setToken('')
    self.assertEqual(one.createAuthenticatedUrl(PAGE), QUrl())

  def test_prepared(self) -> None:
    """A request of the program is made ready, and sent by it alone. The
    words of a form are signed with it."""
    known = QNetworkRequest.KnownHeaders.ContentTypeHeader
    form = 'application/x-www-form-urlencoded'
    for base, ways in ((QAbstractOAuth2, self.second),
                       (QAbstractOAuth, self.second)):
      with self.subTest(base=base.__name__):
        (one, server), request = ways(), QNetworkRequest(PAGE)
        base.prepareRequest(
            one, request, QByteArray(b'GET'), QByteArray(b''))
        self.assertEqual(
            bytes(request.rawHeader('Authorization')), b'Bearer needle')
        self.assertEqual(bytes(request.rawHeader('User-Agent')), b'charon')
        self.assertEqual(server.asked, [])
    for base in (QOAuth1, QAbstractOAuth):
      for body, more in ((b'a=1&b=2', {'a': '1', 'b': '2'}), (b'', {})):
        with self.subTest(base=base.__name__, body=body):
          (one, server), request = self.first(), QNetworkRequest(PAGE)
          request.setHeader(known, QVariant(form))
          base.prepareRequest(
              one, request, QByteArray(b'POST'), QByteArray(body))
          self.assertSigned(Answer(request, b''), 'POST', **more)
          self.assertEqual(server.asked, [])

  def test_leave_of_the_first(self) -> None:
    """OAuth 1 asks for a first token, and has a person say yes to it. It
    asks nobody where it knows no address."""
    for base in (QOAuth1, QAbstractOAuth):
      with self.subTest(base=base.__name__):
        (one, server), shown = self.first(), []
        server.answers['temporary'] = {
            'oauth_token': 'first', 'oauth_token_secret': 'word'}
        one.setTokenCredentials('', '')
        base.grant(one)
        self.assertEqual(server.asked, [])
        one.setTemporaryCredentialsUrl(QUrl('hay:/temporary'))
        one.setTokenCredentialsUrl(QUrl('hay:/token'))
        one.setAuthorizationUrl(QUrl('hay:/sign'))
        one.authorizeWithBrowser.connect(shown.append)
        base.grant(one)
        self.assertEqual(server.asked[0][:2],
                         (KIND.PostOperation, 'temporary'))
        self.until(lambda: shown)
        self.assertEqual(shown[0].path(), '/sign')
        self.assertEqual(queryOf(shown[0]), {'oauth_token': 'first'})
        self.assertEqual(one.status(), STATUS.TemporaryCredentialsReceived)
        self.assertEqual(one.tokenSecret(), 'word')

  def test_shown_to_a_person(self) -> None:
    """The words go behind the address, to who shows it. A flow with a code
    adds its own, and takes only the address it has."""
    words = QMultiMap[str, QVariant]([('x', QVariant('1'))])
    (one, _), shown = self.first(), []
    one.authorizeWithBrowser.connect(shown.append)
    QAbstractOAuth.resourceOwnerAuthorization(one, QUrl('hay:/any'), words)
    self.assertEqual([(each.path(), queryOf(each)) for each in shown],
                     [('/any', {'x': '1'})])
    (flow, _), shown = self.second(), []
    flow.authorizeWithBrowser.connect(shown.append)
    flow.setAuthorizationUrl(QUrl('hay:/sign'))
    flow.resourceOwnerAuthorization(QUrl('hay:/any'), words)
    self.assertEqual(shown, [])
    flow.resourceOwnerAuthorization(QUrl('hay:/sign'), words)
    self.assertEqual(shown[0].path(), '/sign')
    found = queryOf(shown[0])
    self.assertEqual((found['x'], found['client_id'],
                      found['response_type']), ('1', 'me', 'code'))

  def test_leave_with_a_code(self) -> None:
    """The flow with a code has a person say yes at once, where it knows
    both addresses."""
    (one, server), shown = self.second(), []
    one.setToken('')
    one.authorizeWithBrowser.connect(shown.append)
    one.setAuthorizationUrl(QUrl('hay:/sign'))
    one.grant()
    self.assertEqual(shown, [])
    one.setTokenUrl(QUrl('hay:/token'))
    one.grant()
    self.assertEqual(shown[0].path(), '/sign')
    self.assertEqual(queryOf(shown[0])['client_id'], 'me')
    self.assertEqual(queryOf(shown[0])['state'], one.state())
    self.assertEqual(server.asked, [])

  def test_leave_for_a_device(self) -> None:
    """A device asks for the word a person is to type. Of the events that
    come to it, it takes one of a timer."""
    #  Qt gives up at once where the word is no longer good as it would ask
    #  for the first time, and it reads the clock for each of the two.
    server, asked = Server(
        sign={'device_code': 'dev', 'user_code': 'WORD', 'interval': 600,
              'verification_uri': 'hay:/type', 'expires_in': 6000}), []
    one = QOAuth2DeviceAuthorizationFlow(server, None)
    self.takeForQts(one)
    one.authorizeWithUserCode.connect(lambda *args: asked.append(args))
    one.setClientIdentifier('me')
    one.setAuthorizationUrl(QUrl('hay:/sign'))
    one.setTokenUrl(QUrl('hay:/token'))
    one.grant()
    self.assertEqual(server.asked, [
        (KIND.PostOperation, 'sign', b'client_id=me')])
    self.until(lambda: asked)
    self.assertEqual(asked[0][:2], (QUrl('hay:/type'), 'WORD'))
    self.assertIs(one.event(QTimerEvent(12345)), True)
    self.assertIs(one.event(QEvent(QEvent.Type.Show)), False)
    one.stopTokenPolling()
    self.assertFalse(one.isPolling())

  def heardBy(self, one: Any) -> List[Any]:
    """Gives where the words of a token come to that a handler hears."""
    heard = []  # type: List[Any]
    one.tokensReceived.connect(lambda words: heard.append(
        {name: words[name].value() for name in words}))
    return heard

  def test_handlers(self) -> None:
    """Where one is to come back to, and what is made of an answer."""
    reply = Answer(QNetworkRequest(PAGE), b'{"access_token": "new"}')
    reply.setRawHeader(b'Content-Type', b'application/json')
    self.assertAsked(
        QAbstractOAuthReplyHandler, ('callback', (), 'hay:/back'),
        ('networkReplyFinished', (reply,), None), look=lambda each: each)
    oob = QOAuthOobReplyHandler()
    back = QOAuthUriSchemeReplyHandler(QUrl('charon.test://back?x=1'))
    web = QOAuthHttpServerReplyHandler(
        QHostAddress(QHostAddress.SpecialAddress.LocalHost), 0)
    self.addCleanup(back.close)
    self.addCleanup(web.close)
    self.takeForQts(oob, back, web)
    heard, base = self.heardBy(oob), QAbstractOAuthReplyHandler
    oob.networkReplyFinished(reply)
    self.assertEqual(heard, [{'access_token': 'new'}])
    self.assertTrue(web.isListening())
    for one, wanted in ((oob, 'oob'), (back, 'charon.test://back?x=1'),
                        (web, 'http://127.0.0.1:%d/' % web.port())):
      with self.subTest(wanted=wanted):
        self.assertEqual((one.callback(), base.callback(one)),
                         (wanted, wanted))
