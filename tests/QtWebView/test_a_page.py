"""
TestAPage shows pages in a QWebView: some that lie in memory and some in
files, none from the network. By hand: Qt ends the program that makes a
QWebView where it has no plugin for one, as its own kit for Linux; Python
refuses it there, and the rest is skipped.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from contextlib import nullcontext
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QDebug, QEvent
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.occult import Rituals

from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.in_folder import InFolder
from tests.kept_test import KeptTest

if 'QtWebView' not in Rituals.getInstalledParts():
  raise SkipTest('QtWebView is not installed here')

from cutienator import QtWebView
from cutienator.QtWebView import QWebView, QWebViewLoadingInfo
from cutienator.QtWebView import QWebViewSettings

STATUS = QWebViewLoadingInfo.LoadStatus
KINDS = QWebViewSettings.WebAttribute


class TestAPage(KeptTest, InFolder):
  """QWebView and QWebViewSettings."""

  @classmethod
  def setUpClass(cls) -> None:
    """Qt has to get ready before there is an application."""
    super().setUpClass()
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    if QCoreApplication.instance() is not None:
      raise SkipTest('the application was there before the web view')
    QtWebView.initialize()
    cls.app = QGuiApplication(sys.argv[:1])
    cls.isThere = any(
        os.path.isdir(os.path.join(str(path), 'webview'))
        for path in QCoreApplication.libraryPaths())

  def view(self, *where: Any) -> Any:
    """One of its own, and what is told of its loading."""
    if not self.isThere:
      self.skipTest('Qt has no plugin for a QWebView here')
    one, told = QWebView(*where), []  # type: Any
    one.loadingChanged.connect(lambda about: told.append(about.status()))
    one.resize(300, 200)
    one.show()
    return one, told

  def load(self, one: Any, told: List[Any], ask: Any) -> None:
    """Has it load something, and waits until that is there."""
    del told[:]
    ask()
    self.until(lambda: STATUS.Succeeded in told and not one.isLoading())

  def file(self, name: str) -> QUrl:
    """A page of its own name, in the folder of the test."""
    self.write('%s.html' % name, b'<title>%s</title>' % name.encode())
    return QUrl.fromLocalFile('%s/%s.html' % (self.folder, name))

  def test_no_plugin(self) -> None:
    """Python refuses what would end the program in C++."""
    if self.isThere:
      self.skipTest('Qt has a plugin for a QWebView here')
    for where in ((), (self.app.primaryScreen(),), (QWindow(),)):
      with self.subTest(where=len(where)):
        with self.assertRaises(RuntimeError):
          QWebView(*where)

  def test_page_in_memory(self) -> None:
    """Its name, its place, and how far it is."""
    one, told = self.view()
    names, far, places = [], [], []  # type: Any
    one.titleChanged.connect(names.append)
    one.loadProgressChanged.connect(far.append)
    one.urlChanged.connect(places.append)
    self.assertEqual((one.title(), one.canGoBack()), ('', False))
    place = QUrl('http://hay.test/a')
    self.load(one, told, lambda: one.loadHtml(
        '<title>Hay</title><p>needle', place))
    self.assertEqual(told[0], STATUS.Started)
    self.assertEqual((one.title(), one.url()), ('Hay', place))
    self.assertEqual((names[-1], far[-1], one.loadProgress()),
                     ('Hay', 100, 100))
    self.assertIn(place, places + [one.url()])
    self.assertFalse(one.isLoading() or one.canGoForward())
    heard = []  # type: List[Any]
    one.runJavaScript('document.body.textContent', heard.append)
    self.until(lambda: heard)
    self.assertEqual(heard, ['needle'])

  def test_there_and_back(self) -> None:
    """From one page to the next, back, forth, and once more."""
    one, told = self.view(self.app.primaryScreen())
    one.settings().setAttribute(KINDS.AllowFileAccess, True)
    first, second = self.file('hay'), self.file('needle')
    self.load(one, told, lambda: one.setUrl(first))
    self.assertEqual((one.url(), one.title()), (first, 'hay'))
    self.assertFalse(one.canGoBack())
    self.load(one, told, lambda: one.setUrl(second))
    self.assertEqual((one.title(), one.canGoBack()), ('needle', True))
    self.load(one, told, one.goBack)
    self.assertEqual((one.title(), one.canGoBack(), one.canGoForward()),
                     ('hay', False, True))
    self.load(one, told, one.goForward)
    self.assertEqual((one.title(), one.canGoForward()), ('needle', False))
    self.write('needle.html', b'<title>cow</title>')
    self.load(one, told, one.reload)
    self.assertEqual((one.title(), one.url()), ('cow', second))
    #  What is there already is not stopped any more.
    one.stop()
    self.assertEqual(one.title(), 'cow')

  def test_in_a_window(self) -> None:
    """Built into a window of the program; and an event of the program is
    taken, as every QObject takes it, and one of Qt's own is not."""
    window = QWindow()
    window.resize(320, 240)
    window.show()
    one, told = self.view(window)
    self.assertIs(one.parent(), window)
    self.load(one, told, lambda: one.loadHtml('<title>Inside</title>'))
    self.assertEqual(one.title(), 'Inside')
    for how in (nullcontext, asQts):
      with self.subTest(how=how.__name__), how(one):
        self.assertTrue(one.event(QEvent(QEvent.Type.User)))
        self.assertFalse(one.event(QEvent(QEvent.Type.LanguageChange)))

  def test_settings(self) -> None:
    """Each kept, and one of them at work."""
    one, told = self.view()
    about = one.settings()
    self.assertIsInstance(about, QWebViewSettings)
    #  Not switched: the plugin on QtWebEngine has no 'AllowFileAccess', and
    #  with 'LocalStorageEnabled' off and on again the next view ends the
    #  program in Qt 6.12, in C++ too.
    self.assertTrue(about.testAttribute(KINDS.LocalStorageEnabled))
    for kind in (KINDS.JavaScriptEnabled,
                 KINDS.LocalContentCanAccessFileUrls):
      with self.subTest(kind=kind.name):
        was = about.testAttribute(kind)
        about.setAttribute(kind, not was)
        self.assertEqual(about.testAttribute(kind), not was)
        about.setAttribute(kind, was)
        self.assertEqual(about.testAttribute(kind), was)
    page = ('<title>Hay</title><script>document.title = "Needle"'
            '</script>')
    for isOn, wanted in ((False, 'Hay'), (True, 'Needle')):
      about.setAttribute(KINDS.JavaScriptEnabled, isOn)
      self.load(one, told, lambda: one.loadHtml(page))
      self.until(lambda: one.title() == wanted)

  def test_who_asks(self) -> None:
    """The name the browser goes by."""
    one, _ = self.view()
    heard = []  # type: List[Any]
    self.assertIn('Mozilla', one.httpUserAgentString())
    one.httpUserAgentStringChanged.connect(heard.append)
    one.setHttpUserAgentString('Hay/1.0')
    self.assertEqual(one.httpUserAgentString(), 'Hay/1.0')
    self.until(lambda: heard)
    self.assertEqual(heard, ['Hay/1.0'])

  def test_cookies(self) -> None:
    """Put in by the program, and taken out, one and all."""
    one, _ = self.view()
    came, went = [], []  # type: Any
    one.cookieAdded.connect(lambda *args: came.append(args))
    one.cookieRemoved.connect(lambda *args: went.append(args))
    for name in 'abc':
      one.setCookie('hay.test', name, 'needle')
    self.until(lambda: len(came) == 3)
    self.assertEqual({each[1] for each in came}, {*'abc'})
    self.assertEqual({each[0].lstrip('.') for each in came}, {'hay.test'})
    one.deleteCookie('hay.test', 'b')
    self.until(lambda: went)
    self.assertEqual([each[1] for each in went], ['b'])
    one.deleteAllCookies()
    self.until(lambda: len(went) == 3)
    self.assertEqual({each[1] for each in went}, {*'abc'})

  def test_signals(self) -> None:
    """Each hands on what the program emits it with."""
    one, _ = self.view()
    about, heard = QWebViewLoadingInfo(), []  # type: Any
    for signal, handed in (
        (one.titleChanged, ('hay',)), (one.loadProgressChanged, (7,)),
        (one.urlChanged, (QUrl('http://hay.test'),)),
        (one.httpUserAgentStringChanged, ('Hay',)),
        (one.cookieAdded, ('hay.test', 'a')),
        (one.cookieRemoved, ('hay.test', 'b'))):
      with self.subTest(handed=handed):
        del heard[:]

        def note(*args: Any) -> None:
          """Keeps what came."""
          heard.append(args)

        signal.connect(note)
        signal.emit(*handed)
        signal.disconnect(note)
        self.assertEqual(heard, [handed])
    del heard[:]
    one.loadingChanged.connect(
        lambda each: heard.append((each.status(), each.errorString())))
    one.loadingChanged.emit(about)
    self.assertEqual(heard, [(STATUS.Started, '')])

  def test_in_words(self) -> None:
    """What a QDebug writes, asked and by the class's own way."""
    about, out = QWebViewLoadingInfo(), QByteArray()
    about.__rlshift__(QDebug(out))
    self.assertIn('QWebViewLoadingInfo', bytes(out).decode())
    self.assertEqual(bytes(out).decode(), CharonTest.debugged(about))
