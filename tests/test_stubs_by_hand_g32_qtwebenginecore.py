"""
TestStubsByHandG32QtWebEngineCore tests the stubs of QtWebEngineCore
written by hand on 2026-12-06, the functions taking a function of C++
(std::function): 'QWebEngineCookieStore.setCookieFilter',
'QWebEnginePage.findText', 'toHtml' and 'toPlainText', and
'QWebEngineProfile.requestIconForIconURL', 'requestIconForPageURL',
'setCryptoModulePasswordFunction' and 'setNotificationPresenter'. What is
refused in Python runs everywhere. What stands on a ritual runs against
the real target files, and is skipped, saying so, where the target files
here do not have the ritual yet: the four horsemen build them.

A page is loaded from a small server of Python on this machine
(127.0.0.1), which sets a cookie. The tests wait for Qt by
'processEvents', not by a loop of events: an exception kept by
'Rituals.keepException' is then raised as 'processEvents' returns.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import unittest
import threading
import time
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  The page the server gives, and the cookie it sets.
_PAGE = (b'<html><head><title>T</title></head><body><p>hej hej</p>'
         b'</body></html>')


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once, or None where
  another test made a QCoreApplication, which QtWebEngine cannot use."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  if not isinstance(found, QGuiApplication):
    return None
  return found


def _serve() -> Any:
  """Starts a server of Python on 127.0.0.1 giving '_PAGE' at every path
  with a cookie of its own, and gives it."""
  from http.server import BaseHTTPRequestHandler, HTTPServer

  def answer(handler: Any) -> None:
    """Gives the page and sets a cookie."""
    handler.send_response(200)
    handler.send_header('Content-Type', 'text/html')
    handler.send_header('Set-Cookie', 'g32=%d; Path=/' % id(handler))
    handler.end_headers()
    handler.wfile.write(_PAGE)

  def quiet(handler: Any, *args: Any) -> None:
    """Writes nothing for each request."""

  handlerClass = type('PageHandler', (BaseHTTPRequestHandler,), dict(
      do_GET=answer, log_message=quiet))
  server = HTTPServer(('127.0.0.1', 0), handlerClass)
  threading.Thread(target=server.serve_forever, daemon=True).start()
  return server


def _wait(until: Callable[[], Any], seconds: float = 15.0) -> Any:
  """Lets Qt work until 'until' gives something true, or the time is up,
  and gives what 'until' gives then."""
  from cutienator.QtCore import QCoreApplication
  end = time.monotonic() + seconds
  while not until() and time.monotonic() < end:
    QCoreApplication.processEvents()
    time.sleep(0.005)
  return until()


def _waiting() -> int:
  """Gives how many functions of Python Qt holds through
  'QWebEngineProfile._keepForQt'."""
  from cutienator.QtWebEngineCore import _q_web_engine_profile
  state = vars(_q_web_engine_profile).get('__kept_for_qt__', None)
  return 0 if state is None else len(state[0])


class TestStubsByHandG32QtWebEngineCore(BaseTest):
  """The stubs of QtWebEngineCore written by hand on 2026-12-06."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, a profile off the record, a page of it and the
    server. Chromium's sandbox and its use of the graphics card are
    turned off where nothing says otherwise: on gcheap, which has
    neither, Chromium ends the program without."""
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')
    if cls.app is None:
      return
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    cls.server = _serve()
    cls.base = 'http://127.0.0.1:%d/' % cls.server.server_port
    cls.profile = QWebEngineProfile()
    cls.page = QWebEnginePage(cls.profile)

  @classmethod
  def tearDownClass(cls) -> None:
    """Stops the server."""
    server = getattr(cls, 'server', None)
    if server is not None:
      server.shutdown()
      server.server_close()

  def setUp(self) -> None:
    """Skips where QtWebEngine has no application it can use."""
    if self.app is None:
      self.skipTest('a QCoreApplication of another test runs: QtWebEngine '
                    'needs a QGuiApplication')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _load(self, path: str = '') -> None:
    """Loads a page of the server into the page of the tests."""
    from cutienator.QtCore import QUrl
    done = []  # type: List[bool]
    slot = done.append
    self.page.loadFinished.connect(slot)
    try:
      self.page.load(QUrl(self.base + path))
      self.assertTrue(_wait(lambda: done))
    finally:
      self.page.loadFinished.disconnect(slot)
    self.assertEqual(done, [True])

  def test_refused_before_cpp(self) -> None:
    """What Qt could not call with what it hands over, or a number too
    large for C++'s 'int', is refused in Python, and nothing is kept."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineCore import QWebEnginePage
    profile, page = self.profile, self.page
    store = profile.cookieStore()
    before = _waiting()
    url = QUrl(self.base)
    with self.assertRaises(TypeException):
      profile.requestIconForIconURL(url, 16, 5)
    with self.assertRaises(TypeError):
      profile.requestIconForIconURL(url, 16, lambda icon: None)
    with self.assertRaises(TypeError):
      profile.requestIconForPageURL(url, 16, lambda icon, iconUrl: None)
    with self.assertRaises(OverflowError):
      profile.requestIconForPageURL(url, 2 ** 31, lambda i, a, b: None)
    with self.assertRaises(OverflowError):
      profile.requestIconForIconURL(url, -2 ** 31 - 1, lambda i, a: None)
    with self.assertRaises(TypeException):
      profile.setCryptoModulePasswordFunction('secret')
    with self.assertRaises(TypeError):
      profile.setCryptoModulePasswordFunction(lambda first: b'')
    with self.assertRaises(TypeError):
      profile.setNotificationPresenter(lambda: None)
    with self.assertRaises(TypeException):
      store.setCookieFilter(3)
    with self.assertRaises(TypeError):
      store.setCookieFilter(lambda: True)
    with self.assertRaises(TypeException):
      page.toHtml(None)
    with self.assertRaises(TypeError):
      page.toPlainText(lambda text, more: None)
    with self.assertRaises(TypeException):
      page.findText('hej', QWebEnginePage.FindFlags(), 7)
    with self.assertRaises(TypeError):
      page.findText('hej', QWebEnginePage.FindFlags(), lambda: None)
    self.assertEqual(_waiting(), before)

  def test_page_texts(self) -> None:
    """'toHtml' and 'toPlainText' hand the callback the text as a str,
    once, and Qt lets go of the callback after that call."""
    page = self.page
    self._load()
    html = []  # type: List[str]

    def given(text: str) -> None:
      """Notes the text."""
      html.append(text)

    held = weakref.ref(given)
    self._orSkip(lambda: page.toHtml(given))
    del given
    self.assertTrue(_wait(lambda: html))
    self.assertEqual(len(html), 1)
    self.assertIsInstance(html[0], str)
    self.assertIn('<p>hej hej</p>', html[0])
    self.assertTrue(_wait(lambda: (gc.collect(), held() is None)[1], 5))
    plain = []  # type: List[str]
    page.toPlainText(plain.append)
    self.assertTrue(_wait(lambda: plain))
    self.assertEqual(len(plain), 1)
    self.assertIsInstance(plain[0], str)

  def test_find_text(self) -> None:
    """'findText' hands the callback a QWebEngineFindTextResult of its
    own; left out, or None, there is no callback."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineFindTextResult
    page = self.page
    self._load()
    found = []  # type: List[Any]
    self._orSkip(lambda: page.findText(
        'hej', QWebEnginePage.FindFlags(), found.append))
    self.assertTrue(_wait(lambda: found))
    self.assertIsInstance(found[0], QWebEngineFindTextResult)
    self.assertIsInstance(found[0].numberOfMatches(), int)
    self.assertGreaterEqual(found[0].numberOfMatches(), 0)
    backward = []  # type: List[int]
    flags = (QWebEnginePage.FindFlag.FindBackward
             | QWebEnginePage.FindFlag.FindCaseSensitively)
    page.findText(
        'hej', flags, lambda result: backward.append(result.activeMatch()))
    self.assertTrue(_wait(lambda: backward))
    before = _waiting()
    page.findText('hej')
    page.findText('hej', QWebEnginePage.FindFlags())
    page.findText('', QWebEnginePage.FindFlags(), None)
    self.assertEqual(_waiting(), before)

  def test_cookie_filter(self) -> None:
    """The filter is called with a FilterRequest of its own for the
    cookies of a page, is held while Qt keeps it, and let go when None
    takes its place."""
    from cutienator.QtWebEngineCore import QWebEngineCookieStore
    store = self.profile.cookieStore()
    asked = []  # type: List[Any]

    def allow(request: Any) -> bool:
      """Notes the request and allows the cookie."""
      asked.append(request)
      return True

    held = weakref.ref(allow)
    self._orSkip(lambda: store.setCookieFilter(allow))
    del allow
    gc.collect()
    self.assertIsNotNone(held())
    try:
      self._load('filtered')
      self.assertTrue(_wait(lambda: asked))
      request = asked[0]
      self.assertIsInstance(request, QWebEngineCookieStore.FilterRequest)
      self.assertEqual(request.firstPartyUrl.host(), '127.0.0.1')
      self.assertEqual(request.origin.host(), '127.0.0.1')
      self.assertFalse(request.thirdParty)
    finally:
      store.setCookieFilter(None)
    del asked[:]
    self.assertTrue(_wait(lambda: (gc.collect(), held() is None)[1], 5))

  def test_icons(self) -> None:
    """A profile off the record has no icons: the callback is called with
    an empty QIcon and the URLs, each a copy of its own, and let go."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QIcon
    profile = self.profile
    url = QUrl(self.base + 'favicon.ico')
    icons = []  # type: List[Any]

    def given(icon: Any, iconUrl: Any) -> None:
      """Notes what Qt hands over."""
      icons.append((icon, iconUrl))

    held = weakref.ref(given)
    self._orSkip(lambda: profile.requestIconForIconURL(url, 16, given))
    del given
    self.assertTrue(_wait(lambda: icons))
    icon, iconUrl = icons[0]
    self.assertIsInstance(icon, QIcon)
    self.assertTrue(icon.isNull())
    self.assertEqual(iconUrl.toString(), url.toString())
    self.assertTrue(_wait(lambda: (gc.collect(), held() is None)[1], 5))
    pages = []  # type: List[Any]
    pageUrl = QUrl(self.base)
    profile.requestIconForPageURL(
        pageUrl, 16, lambda i, a, b: pages.append((i, a, b)))
    self.assertTrue(_wait(lambda: pages))
    icon, iconUrl, givenUrl = pages[0]
    self.assertIsInstance(icon, QIcon)
    self.assertIsInstance(iconUrl, QUrl)
    self.assertEqual(givenUrl.toString(), pageUrl.toString())

  def test_password_function(self) -> None:
    """The password function is held while Qt keeps it, and let go when
    another, or None, takes its place."""
    profile = self.profile

    def first(name: bytes, other: bytes, again: bool) -> bytes:
      """Gives a password."""
      return b'secret'

    def second(name: bytes, other: bytes, again: bool) -> bytes:
      """Gives another password."""
      return b'\x00other'

    firstHeld, secondHeld = weakref.ref(first), weakref.ref(second)
    self._orSkip(lambda: profile.setCryptoModulePasswordFunction(first))
    del first
    gc.collect()
    self.assertIsNotNone(firstHeld())
    profile.setCryptoModulePasswordFunction(second)
    del second
    self.assertTrue(_wait(lambda: (gc.collect(), firstHeld() is None)[1]))
    self.assertIsNotNone(secondHeld())
    profile.setCryptoModulePasswordFunction(None)
    self.assertTrue(_wait(lambda: (gc.collect(), secondHeld() is None)[1]))

  def test_notification_presenter(self) -> None:
    """The presenter is handed each notification a page shows, which
    Python owns: it goes when the program lets go of it."""
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineCore import QWebEngineNotification
    from cutienator.QtWebEngineCore import QWebEnginePermission
    profile, page = self.profile, self.page
    shown = []  # type: List[Any]
    self._orSkip(lambda: profile.setNotificationPresenter(shown.append))
    try:
      self._load('notify')
      kind = QWebEnginePermission.PermissionType.Notifications
      profile.queryPermission(QUrl(self.base), kind).grant()
      page.runJavaScript('new Notification("Hi", {body: "there"});')
      self.assertTrue(_wait(lambda: shown))
      notification = shown.pop()
      self.assertIsInstance(notification, QWebEngineNotification)
      self.assertEqual(notification.title(), 'Hi')
      self.assertEqual(notification.message(), 'there')
      self.assertEqual(notification.origin().host(), '127.0.0.1')
      held = weakref.ref(notification)
      del notification
      gc.collect()
      self.assertIsNone(held())
    finally:
      profile.setNotificationPresenter(None)

  def test_raised_where_python_was(self) -> None:
    """What a callback raises, and a filter giving anything but True or
    False, is raised where Python was, and Qt goes on."""
    page, store = self.page, self.profile.cookieStore()
    self._load()

    def failing(text: str) -> None:
      """Raises."""
      raise ValueError('from the callback')

    self._orSkip(lambda: page.toHtml(failing))
    with self.assertRaises(ValueError):
      _wait(lambda: False, 5)
    store.setCookieFilter(lambda request: 1)
    try:
      with self.assertRaises(TypeError):
        self._load('again')
        _wait(lambda: False, 2)
    finally:
      store.setCookieFilter(None)
    html = []  # type: List[str]
    page.toHtml(html.append)
    self.assertTrue(_wait(lambda: html))
