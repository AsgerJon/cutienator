"""
TestPages loads pages this program has written itself, and none from outside,
into QWebEnginePage and QWebEngineView. By hand: Charon leaves what works on
the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication, Qt
from cutienator.QtCore import QStringList, QUrl
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HTML = """<title>Hay</title><body style="height: 3000px">
<p id="word">needle in the hay</p>
<iframe name="inner" srcdoc="<title>inner</title>"></iframe>
<script>console.log('said');</script></body>"""


class TestPages(KeptTest, InFolder):
  """QWebEnginePage, QWebEngineProfile and QWebEngineView."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a profile that writes nothing down. Chromium's
    sandbox and its use of the graphics card are turned off where nothing
    says otherwise: a machine that has neither ends the program without."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web view needs a QApplication')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def load(self, one: Any, *args: Any, name: str = 'setHtml') -> List[bool]:
    """Has something loaded, and waits until it is there."""
    done = []  # type: List[bool]
    one.loadFinished.connect(done.append)
    getattr(one, name)(*args)
    self.until(lambda: done, 60.0)
    one.loadFinished.disconnect(done.append)
    return done

  def test_page(self) -> None:
    """What it is called, what is in it, and what is found in it."""
    from cutienator.QtWebEngineCore import QWebEnginePage

    class Page(QWebEnginePage):
      """One that notes what scripts say."""

      said = []  # type: List[str]

      def javaScriptConsoleMessage(self, level: Any, message: str, line: int,
                                   source: str) -> None:
        """Notes a line."""
        self.said.append(message)

    one, started, titles, going = Page(self.profile), [], [], []
    one.loadStarted.connect(lambda: started.append(1))
    one.loadProgress.connect(going.append)
    one.titleChanged.connect(titles.append)
    self.assertIs(one.profile(), self.profile)
    base = QUrl('https://example.org/base')
    self.assertEqual(self.load(one, HTML, base), [True])
    self.assertEqual(started, [1])
    self.assertEqual(going[-1], 100)
    self.assertFalse(one.isLoading())
    self.until(lambda: one.title() == 'Hay')
    self.assertEqual(titles[-1], 'Hay')
    self.assertEqual(one.url(), base)
    self.until(lambda: 'said' in one.said)
    got = []  # type: List[Any]
    one.toHtml(got.append)
    self.until(lambda: got)
    self.assertIn('needle', got[0])
    one.toPlainText(lambda text: got.append(text))
    self.until(lambda: len(got) == 2)
    self.assertIn('needle in the hay', got[1])
    self.assertNotIn('<p', got[1])
    one.runJavaScript(
        "getSelection().selectAllChildren(document.getElementById('word'))")
    self.until(one.hasSelection)
    self.assertEqual(one.selectedText(), 'needle in the hay')
    self.assertIsNotNone(one.findFrameByName('inner'))
    self.assertGreater(one.renderProcessPid(), 0)

  def test_settings(self) -> None:
    """Each is read back."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one = QWebEnginePage(self.profile)
    self.assertKept(one, 'zoomFactor', 1.5, 1.0, signal='none')
    self.assertKept(one, 'backgroundColor', QColor(1, 2, 3))
    self.assertKept(one, 'audioMuted', True, False, ask='isAudioMuted')
    #  No view shows it.
    self.assertFalse(one.isVisible())
    self.assertFalse(one.recentlyAudible())
    self.assertFalse(one.hasSelection())
    self.assertEqual(one.selectedText(), '')
    self.assertTrue(one.iconUrl().isEmpty())
    other = QWebEnginePage(self.profile)
    one.setDevToolsPage(other)
    self.assertIs(one.devToolsPage(), other)
    self.assertIs(other.inspectedPage(), one)
    one.setDevToolsPage(None)
    self.assertIsNone(one.devToolsPage())
    self.assertNotEqual(one.devToolsId(), '')
    state = QWebEnginePage.LifecycleState
    self.assertEqual(one.lifecycleState(), state.Active)

  def test_content_and_paper(self) -> None:
    """Bytes of a kind, and a page as PDF."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one = QWebEnginePage(self.profile)
    self.assertEqual(self.load(
        one, QByteArray(b'plain words'), 'text/plain', QUrl(),
        name='setContent'), [True])
    got = []  # type: List[Any]
    one.toPlainText(got.append)
    self.until(lambda: got)
    self.assertEqual(got, ['plain words'])
    one.printToPdf('%s/a.pdf' % self.folder)
    written = []  # type: List[Any]
    one.pdfPrintingFinished.connect(
        lambda path, isGood: written.append((path, isGood)))
    self.until(lambda: written)
    self.assertEqual(written, [('%s/a.pdf' % self.folder, True)])
    self.assertTrue(self.read('a.pdf').startswith(b'%PDF-'))

  def test_scheme(self) -> None:
    """A scheme of the program's own, answered by it; a wish of the page for
    another address the program may refuse."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestJob
    from cutienator.QtWebEngineCore import QWebEngineUrlSchemeHandler
    asked, wishes, held = [], [], []

    class Answers(QWebEngineUrlSchemeHandler):
      """Gives a page for any address."""

      def requestStarted(self, job: QWebEngineUrlRequestJob) -> None:
        """Answers one."""
        asked.append(job.requestUrl().path())
        device = QBuffer(job)
        device.setData(b'<title>own</title>')
        held.append(device)
        job.reply(b'text/html', device)

    class Page(QWebEnginePage):
      """One that goes only where the scheme is its own."""

      def acceptNavigationRequest(self, url: QUrl, kind: Any,
                                  isMain: bool) -> bool:
        """Notes the wish."""
        wishes.append(url.scheme())
        return url.scheme() == 'hay'

    profile, handler = QWebEngineProfile(), Answers()
    profile.installUrlSchemeHandler(b'hay', handler)
    self.assertIs(profile.urlSchemeHandler(b'hay'), handler)
    one = Page(profile)
    self.assertEqual(
        self.load(one, QUrl('hay:stack/a'), name='load'), [True])
    self.assertEqual(asked, ['stack/a'])
    self.until(lambda: one.title() == 'own')
    one.load(QUrl('https://example.org/'))
    self.until(lambda: 'https' in wishes)
    self.assertEqual(one.title(), 'own')
    profile.removeUrlSchemeHandler(handler)
    self.assertIsNone(profile.urlSchemeHandler(b'hay'))
    del one

  def test_profile(self) -> None:
    """What all pages of a profile share."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    self.assertTrue(self.profile.isOffTheRecord())
    self.assertEqual(self.profile.storageName(), '')
    #  One off the record has no folder, whatever it is told.
    self.profile.setCachePath('%s/cache' % self.folder)
    self.assertEqual(self.profile.cachePath(), '')
    one = QWebEngineProfile()
    self.assertKept(one, 'httpUserAgent', 'Hay/1.0')
    self.assertKept(one, 'httpAcceptLanguage', 'da')
    self.assertKept(one, 'httpCacheMaximumSize', 1 << 20)
    self.assertKept(one, 'downloadPath', self.folder)
    kind = QWebEngineProfile.HttpCacheType
    one.setHttpCacheType(kind.NoCache)
    self.assertEqual(one.httpCacheType(), kind.NoCache)
    policy = QWebEngineProfile.PersistentCookiesPolicy
    one.setPersistentCookiesPolicy(policy.NoPersistentCookies)
    self.assertEqual(
        one.persistentCookiesPolicy(), policy.NoPersistentCookies)
    self.assertFalse(one.isSpellCheckEnabled())
    one.setSpellCheckLanguages(QStringList(['da-DK']))
    self.assertEqual([*one.spellCheckLanguages()], ['da-DK'])
    self.assertFalse(one.visitedLinksContainsUrl(QUrl('https://a.org')))
    self.assertEqual(len(one.listAllPermissions()), 0)
    one.clearAllVisitedLinks()
    done = []  # type: List[int]
    one.clearHttpCacheCompleted.connect(lambda: done.append(1))
    one.clearHttpCache()
    self.until(lambda: done)

  def test_view(self) -> None:
    """A widget with a page in it."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    one = QWebEngineView(self.profile)
    self.assertEqual(self.load(one, HTML), [True])
    self.until(lambda: one.title() == 'Hay')
    self.assertIs(QWebEngineView.forPage(one.page()), one)
    self.assertIs(one.history(), one.page().history())
    self.assertIs(one.settings(), one.page().settings())
    self.assertKept(one, 'zoomFactor', 2.0, 1.0)
    self.assertFalse(one.hasSelection())
    self.assertGreater(one.sizeHint().width(), 0)
    #  What nobody sees is not searched.
    one.resize(400, 300)
    one.show()
    self.until(one.page().isVisible)
    counts = []  # type: List[int]
    one.findText('hay', QWebEnginePage.FindFlag.FindCaseSensitively,
                 lambda found: counts.append(found.numberOfMatches()))
    self.until(lambda: counts)
    self.assertEqual(counts, [1])
    one.triggerPageAction(QWebEnginePage.WebAction.SelectAll)
    self.until(one.hasSelection)
    self.assertIn('needle', one.selectedText())
    self.assertFalse(one.pageAction(
        QWebEnginePage.WebAction.Back).isEnabled())
    page = QWebEnginePage(self.profile)
    one.setPage(page)
    self.assertIs(one.page(), page)
    self.assertIs(page.profile(), self.profile)
    one.stop()
