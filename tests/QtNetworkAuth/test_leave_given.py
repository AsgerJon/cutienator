"""
TestLeaveGiven has a program ask for leave as OAuth 2 describes it, from a
server of Python's own on this machine. By hand: Charon leaves what works on
the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable
from urllib.parse import parse_qs

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QCoreApplication, QEventLoop
from cutienator.QtCore import QSet, QUrl, QUrlQuery
from cutienator.QtNetwork import QHostAddress, QNetworkAccessManager
from cutienator.QtNetwork import QNetworkProxy, QNetworkRequest
from cutienator.QtNetworkAuth import QAbstractOAuth
from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow
from cutienator.QtNetworkAuth import QOAuthHttpServerReplyHandler


class Handler(BaseHTTPRequestHandler):
  """Gives a token for a code, and a new one for an old one."""

  protocol_version = 'HTTP/1.1'

  def do_POST(self) -> None:
    """Answers the program."""
    size = int(self.headers.get('Content-Length', 0))
    asked = parse_qs(self.rfile.read(size).decode())
    self.server.asked.append(asked)
    isNew = asked.get('grant_type') == ['refresh_token']
    data = json.dumps({
        'access_token': 'second' if isNew else 'first',
        'refresh_token': 'again', 'token_type': 'Bearer',
        'expires_in': 3600}).encode()
    self.send_response(200)
    self.send_header('Content-Type', 'application/json')
    self.send_header('Content-Length', str(len(data)))
    self.end_headers()
    self.wfile.write(data)

  def log_message(self, *args: Any) -> None:
    """Nothing is written down."""


class TestLeaveGiven(BaseTest):
  """QOAuth2AuthorizationCodeFlow and QOAuthHttpServerReplyHandler."""

  @classmethod
  def setUpClass(cls) -> None:
    """The server, in a thread of its own."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    cls.server.daemon_threads = True
    cls.server.asked = []
    thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
    thread.start()

  @classmethod
  def tearDownClass(cls) -> None:
    """Ends the server."""
    cls.server.shutdown()
    cls.server.server_close()
    super().tearDownClass()

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def test_leave(self) -> None:
    """The person says yes, the program gets its token, and a new one."""
    manager = QNetworkAccessManager()
    manager.setProxy(QNetworkProxy(QNetworkProxy.ProxyType.NoProxy))
    one = QOAuth2AuthorizationCodeFlow(manager)
    here = 'http://127.0.0.1:%d' % self.server.server_address[1]
    one.setClientIdentifier('program')
    self.assertEqual(one.clientIdentifier(), 'program')
    one.setAuthorizationUrl(QUrl(here + '/ask'))
    one.setTokenUrl(QUrl(here + '/token'))
    self.assertEqual(one.tokenUrl(), QUrl(here + '/token'))
    one.setRequestedScopeTokens(QSet[QByteArray]([QByteArray(b'read')]))
    handler = QOAuthHttpServerReplyHandler(
        QHostAddress(QHostAddress.SpecialAddress.LocalHost), 0)
    self.assertTrue(handler.isListening())
    handler.setCallbackPath('/back')
    self.assertEqual(handler.callbackPath(), '/back')
    handler.setCallbackText('thanks')
    self.assertEqual(handler.callbackText(), 'thanks')
    one.setReplyHandler(handler)
    self.assertIs(one.replyHandler(), handler)
    pages, states, granted, held = [], [], [], []

    def show(url: QUrl) -> None:
      """Is the browser, in which the person says yes at once."""
      pages.append(url)
      query = QUrlQuery(url)
      back = QUrl(handler.callback())
      answer = QUrlQuery()
      answer.addQueryItem('code', 'yes')
      answer.addQueryItem('state', query.queryItemValue('state'))
      back.setQuery(answer)
      held.append(manager.get(QNetworkRequest(back)))

    one.authorizeWithBrowser.connect(show)
    one.statusChanged.connect(states.append)
    one.granted.connect(lambda: granted.append(1))
    one.grant()
    self.until(lambda: granted)
    self.until(lambda: held[0].isFinished())
    self.assertIn(b'thanks', bytes(held[0].readAll()))
    query = QUrlQuery(pages[0])
    self.assertEqual(query.queryItemValue('client_id'), 'program')
    self.assertEqual(query.queryItemValue('response_type'), 'code')
    self.assertEqual(query.queryItemValue('scope'), 'read')
    self.assertEqual(self.server.asked[0]['code'], ['yes'])
    self.assertEqual(one.token(), 'first')
    self.assertEqual(one.refreshToken(), 'again')
    self.assertEqual(one.status(), QAbstractOAuth.Status.Granted)
    self.assertEqual(states[-1], QAbstractOAuth.Status.Granted)
    one.refreshTokens()
    self.until(lambda: one.token() == 'second')
    self.assertEqual(self.server.asked[1]['refresh_token'], ['again'])
    handler.close()
    self.assertFalse(handler.isListening())
