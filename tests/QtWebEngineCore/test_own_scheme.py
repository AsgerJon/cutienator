"""
TestOwnScheme has a program answer what pages ask of a scheme of its own:
with a page, another place, an error, and by what was sent to it. By hand:
Qt alone makes what they ask with. No page comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, Dict, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QMultiMap, QUrl, Qt
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

FORM = b"""<title>form</title><form id="form" action="hay:sent"
method="post"><input name="word" value="needle"></form>"""


class TestOwnScheme(KeptTest):
  """QWebEngineUrlRequestJob, and QWebEngineLoadingInfo."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scheme is made known before the application is there."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator.QtWebEngineCore import QWebEngineUrlScheme as Scheme
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      one, flag = Scheme(b'hay'), Scheme.Flag
      one.setSyntax(Scheme.Syntax.Path)
      one.setFlags(flag.SecureScheme | flag.CorsEnabled
                   | flag.FetchApiAllowed)
      Scheme.registerScheme(one)
      if Scheme.schemeByName(b'hay').name() != b'hay':
        raise AssertionError('the scheme is not known')
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if Scheme.schemeByName(b'hay').name() != b'hay':
      raise SkipTest('the application was there before the scheme')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestJob
    from cutienator.QtWebEngineCore import QWebEngineUrlSchemeHandler

    class Answers(QWebEngineUrlSchemeHandler):
      """Answers by the path, and notes what was asked."""

      def __init__(self) -> None:
        """Nobody has asked yet."""
        super().__init__()
        self.asked, self.held, self.failed = {}, [], []  # type: Any

      def requestStarted(self, job: QWebEngineUrlRequestJob) -> None:
        """Notes all that a request has, and answers it."""
        try:
          self.answer(job, job.requestUrl().path())
        except Exception as exception:
          self.failed.append(exception)
          job.fail(QWebEngineUrlRequestJob.Error.RequestFailed)

      def answer(self, job: QWebEngineUrlRequestJob, path: str) -> None:
        """Answers one."""
        body = job.requestBody()
        data = b''
        if body is not None:
          body.open(QIODevice.OpenModeFlag.ReadOnly)
          data = bytes(body.readAll())
        self.asked[path] = {
            'method': bytes(job.requestMethod()),
            'from': job.initiator().toString(), 'body': data,
            'headers': {bytes(name): bytes(value) for name, value
                        in job.requestHeaders().items()}}
        errors = QWebEngineUrlRequestJob.Error
        if path == 'moved':
          job.redirect(QUrl('hay:there'))
          return
        if path.startswith('wrong'):
          job.fail(getattr(errors, path[5:]))
          return
        extra = QMultiMap[QByteArray, QByteArray]()
        extra.insert(QByteArray(b'X-Word'), QByteArray(b'needle'))
        job.setAdditionalResponseHeaders(extra)
        device = QBuffer(job)
        device.setData(FORM if path == 'form' else
                       b'<title>%s</title>words' % path.encode())
        self.held.append(device)
        job.reply(b'text/html', device)

    cls.answers = Answers()
    cls.profile = QWebEngineProfile()
    cls.profile.installUrlSchemeHandler(b'hay', cls.answers)

  def setUp(self) -> None:
    """Nobody has asked yet."""
    super().setUp()
    self.answers.asked.clear()
    del self.answers.failed[:]

  def went(self, path: str, one: Any = None) -> Any:
    """Has a page go somewhere, and gives it with what it told."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one = one or QWebEnginePage(self.profile)
    done, told = [], []  # type: Any
    one.loadFinished.connect(done.append)
    one.loadingChanged.connect(told.append)
    one.load(QUrl('hay:' + path))
    self.until(lambda: done, 60.0)
    one.loadFinished.disconnect(done.append)
    one.loadingChanged.disconnect(told.append)
    self.assertEqual(self.answers.failed, [])
    return one, done, told

  def asked(self, path: str) -> Dict[str, Any]:
    """Gives what was asked with a path, once it was."""
    self.until(lambda: path in self.answers.asked, 60.0)
    return self.answers.asked[path]

  def test_answered(self) -> None:
    """A page is given, with a header, and the loading told of."""
    from cutienator.QtWebEngineCore import QWebEngineLoadingInfo as Info
    one, done, told = self.went('here')
    self.assertEqual(done, [True])
    #  Its name may come a moment after the page itself.
    self.until(lambda: one.title() == 'here', 60.0)
    asked = self.asked('here')
    self.assertEqual(asked['method'], b'GET')
    self.assertEqual(asked['body'], b'')
    states = Info.LoadStatus
    self.assertEqual([each.status() for each in told],
                     [states.LoadStartedStatus, states.LoadSucceededStatus])
    self.assertEqual(
        [each.url().toString() for each in told], ['hay:here'] * 2)
    last = told[-1]
    self.assertFalse(last.isErrorPage())
    self.assertFalse(last.isDownload())
    self.assertEqual(last.errorString(), '')
    #  'Even in case of success', as Qt says; or nothing, where Chromium has
    #  no answer at hand yet in that moment.
    domains = Info.ErrorDomain
    self.assertIn((last.errorDomain(), last.errorCode()), [
        (domains.HttpStatusCodeDomain, 200), (domains.NoErrorDomain, 0)])
    self.assertIn(b'needle', [
        bytes(value) for _, value in last.responseHeaders().items()])

  def test_moved(self) -> None:
    """A page may lie elsewhere."""
    one, done, _ = self.went('moved')
    self.assertEqual(done, [True])
    self.assertEqual(one.url(), QUrl('hay:there'))
    self.assertEqual([*self.answers.asked], ['moved', 'there'])
    self.until(lambda: one.title() == 'there', 60.0)

  def test_wrong(self) -> None:
    """A request may be refused, and the page is told why."""
    from cutienator.QtWebEngineCore import QWebEngineLoadingInfo as Info
    codes = []  # type: List[int]
    for name in ('UrlNotFound', 'RequestDenied', 'RequestAborted'):
      with self.subTest(name=name):
        _, done, told = self.went('wrong' + name)
        self.assertEqual(done, [False])
        last = told[-1]
        self.assertNotEqual(
            last.status(), Info.LoadStatus.LoadSucceededStatus)
        codes.append(last.errorCode())
    self.assertEqual(len({*codes}), 3, codes)

  def test_sent(self) -> None:
    """What a form of a page sends arrives, with who has sent it."""
    one, done, _ = self.went('form')
    self.assertEqual(done, [True])
    one.runJavaScript('document.getElementById("form").submit(); 1')
    asked = self.asked('sent')
    self.assertEqual(asked['method'], b'POST')
    self.assertEqual(asked['body'], b'word=needle')
    self.until(lambda: one.title() == 'sent', 60.0)

  def test_asked_by_a_script(self) -> None:
    """A script of a page asks with a header of its own."""
    one, done, _ = self.went('here')
    said = []  # type: List[Any]
    one.runJavaScript(
        'fetch("hay:other", {method: "PUT", body: "stack", headers: '
        '{"X-Own": "needle"}}).then(r => { document.title = '
        '"got " + r.headers.get("X-Word"); }, e => { document.title = '
        '"" + e; }); 1', said.append)
    asked = self.asked('other')
    self.assertEqual(asked['method'], b'PUT')
    self.assertEqual(asked['body'], b'stack')
    self.assertTrue(asked['from'].startswith('hay:'), asked['from'])
    self.assertIn((b'x-own', b'needle'), [
        (name.lower(), value) for name, value in asked['headers'].items()])
    self.until(lambda: one.title().startswith('got'), 60.0)
    self.assertEqual(one.title(), 'got needle')

  def test_sent_elsewhere(self) -> None:
    """What is asked goes by the program first, which sends it elsewhere."""
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    seen = []  # type: List[Any]

    class Watch(QWebEngineUrlRequestInterceptor):
      """Notes what is sent, and sends one address elsewhere."""

      def interceptRequest(self, info: Any) -> None:
        """Looks at one."""
        path, body, data = info.requestUrl().path(), info.requestBody(), b''
        if body is not None:
          body.open(QIODevice.OpenModeFlag.ReadOnly)
          data = bytes(body.readAll())
        seen.append((path, data, info.changed()))
        if path == 'lost':
          info.redirect(QUrl('hay:there'))
          seen.append(('changed', info.changed()))

    watch = Watch()
    self.profile.setUrlRequestInterceptor(watch)
    try:
      one, done, _ = self.went('lost')
      self.assertEqual(done, [True])
      self.assertEqual(one.url(), QUrl('hay:there'))
      self.until(lambda: one.title() == 'there', 60.0)
      self.assertEqual(seen[:2], [('lost', b'', False), ('changed', True)])
      self.assertEqual([*self.answers.asked], ['there'])
      self.went('form', one)
      one.runJavaScript('document.getElementById("form").submit(); 1')
      self.asked('sent')
      self.assertIn(('sent', b'word=needle', False), seen)
    finally:
      self.profile.setUrlRequestInterceptor(None)

  def test_handlers(self) -> None:
    """Handlers are found by their scheme, and go."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    make = type(self.answers)
    profile, one, other = QWebEngineProfile(), make(), make()
    profile.installUrlSchemeHandler(b'hay', one)
    profile.installUrlSchemeHandler(b'stack', one)
    profile.installUrlSchemeHandler(b'needle', other)
    self.assertIs(profile.urlSchemeHandler(b'stack'), one)
    self.assertIs(profile.urlSchemeHandler(b'needle'), other)
    profile.removeUrlScheme(b'stack')
    self.assertIsNone(profile.urlSchemeHandler(b'stack'))
    self.assertIs(profile.urlSchemeHandler(b'hay'), one)
    profile.removeAllUrlSchemeHandlers()
    for name in (b'hay', b'needle'):
      self.assertIsNone(profile.urlSchemeHandler(name))
    self.assertIs(self.profile.urlSchemeHandler(b'hay'), self.answers)

  def test_handlers_of_quick(self) -> None:
    """The profile of Qt Quick keeps them the same way."""
    if 'QtWebEngineQuick' not in Rituals.getInstalledParts():
      self.skipTest('QtWebEngineQuick is not installed here')
    from cutienator.QtWebEngineQuick import QQuickWebEngineProfile
    make = type(self.answers)
    profile, one, other = QQuickWebEngineProfile(), make(), make()
    self.assertIsNone(profile.urlSchemeHandler(b'hay'))
    profile.installUrlSchemeHandler(b'hay', one)
    profile.installUrlSchemeHandler(b'stack', one)
    profile.installUrlSchemeHandler(b'needle', other)
    self.assertIs(profile.urlSchemeHandler(b'hay'), one)
    self.assertIs(profile.urlSchemeHandler(b'needle'), other)
    profile.removeUrlScheme(b'hay')
    self.assertIsNone(profile.urlSchemeHandler(b'hay'))
    self.assertIs(profile.urlSchemeHandler(b'stack'), one)
    profile.removeUrlSchemeHandler(one)
    self.assertIsNone(profile.urlSchemeHandler(b'stack'))
    self.assertIs(profile.urlSchemeHandler(b'needle'), other)
    profile.removeAllUrlSchemeHandlers()
    self.assertIsNone(profile.urlSchemeHandler(b'needle'))
