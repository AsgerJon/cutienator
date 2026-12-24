"""
TestWebRequestsAndProfiles tests what a page of the web engine hands out,
kept too long or never asked for, and the profile of a page.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import time
from typing import TYPE_CHECKING
from unittest import SkipTest, main

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestWebRequestsAndProfiles(BaseTest):
  """The ledger's P267, P269, P270 and a part of P272."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests; see
    'test_ledger_p134_web_answers.py' for the two variables."""
    for partName in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator.QtCore import QCoreApplication, Qt
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])

  def _wait(self, until: Callable, seconds: float = 30.) -> Any:
    """Lets Qt work until 'until' gives something true."""
    end = time.monotonic() + seconds
    while not until() and time.monotonic() < end:
      self.app.processEvents()
      time.sleep(0.005)
    return until()

  def _remove(self, one: Any) -> None:
    """Asks Qt to remove an object, now."""
    from cutienator.QtCore import QCoreApplication, QEvent
    one.deleteLater()
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)

  def _refused(self, *uses: Callable) -> None:
    """Each use is refused."""
    for use in uses:
      with self.assertRaises(RuntimeError):
        use()

  def _loads(self, page: Any, title: str) -> None:
    """Has a page show another title."""
    page.setHtml('<title>%s</title><p>a</p>' % title)
    self.assertTrue(self._wait(lambda: page.title() == title))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUESTS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_headers_and_a_kept_request(self) -> None:
    """A header HTTP does not allow is refused where it is written, and what
    the interceptor was handed is over as it is back."""
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    kept, seen = [], []

    class Hears(QWebEngineUrlRequestInterceptor):
      """Writes headers and keeps the request."""

      def interceptRequest(self, info: Any) -> None:
        """Tries a few."""
        for name, value in (
            (b'a b', b'1'), (b'', b'1'), (b'x\0', b'1'), (b'x-a', b'1\n2'),
            (b'x-a', b'1\r'), (b'x-a', b'\0')):
          try:
            info.setHttpHeader(name, value)
          except ValueError:
            seen.append(name)
        info.setHttpHeader(b'x-a', b'1')
        kept.append((info, info.requestUrl()))

    profile, hears = QWebEngineProfile(), Hears()
    profile.setUrlRequestInterceptor(hears)
    page = QWebEnginePage(profile)
    page.load(QUrl('http://127.0.0.1:9/'))
    self.assertTrue(self._wait(lambda: kept))
    self.assertEqual(seen[:6], [b'a b', b'', b'x\0', *[b'x-a'] * 3])
    self.app.processEvents()
    info, url = kept[0]
    self.assertEqual(url.host(), '127.0.0.1')
    self._refused(
        info.requestUrl, info.httpHeaders, lambda: info.block(True))
    with self.assertRaises(ValueError):
      profile.setHttpAcceptLanguage('da\nen')
    profile.setHttpAcceptLanguage('da-DK,da')
    self.assertEqual(profile.httpAcceptLanguage(), 'da-DK,da')

  def test_requests_nobody_made(self) -> None:
    """One the program made itself asks for nothing, and neither does its
    copy."""
    from cutienator.QtWebEngineCore import QWebEngineFullScreenRequest
    from cutienator.QtWebEngineCore import (
        QWebEngineRegisterProtocolHandlerRequest)
    whole = QWebEngineFullScreenRequest()
    self.assertFalse(whole.toggleOn())
    for one in (whole, QWebEngineFullScreenRequest(whole)):
      self._refused(one.accept, one.reject)
    asks = QWebEngineRegisterProtocolHandlerRequest()
    for one in (asks, QWebEngineRegisterProtocolHandlerRequest(asks)):
      self._refused(one.accept, one.reject, one.origin, one.scheme)

  def test_no_menu_and_no_file(self) -> None:
    """A menu is for what was clicked on; and no name of a file is as an
    empty one."""
    from cutienator.QtCore import QTimer
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    from cutienator.QtWidgets import QFileDialog
    view = QWebEngineView()
    self.assertIsNone(view.lastContextMenuRequest())
    self._refused(view.createStandardContextMenu)
    timer, closed = QTimer(), []

    def closes() -> None:
      """Closes the dialog, as a user does."""
      dialog = self.app.activeModalWidget()
      if isinstance(dialog, QFileDialog):
        closed.append(dialog)
        dialog.reject()

    timer.timeout.connect(closes)
    timer.start(50)
    mode = QWebEnginePage.FileSelectionMode.FileSelectOpen
    self.assertEqual([*view.page().chooseFiles(mode, [], [])], [])
    for kinds in (['.png'], ['image/png', 'image/*']):
      self.assertEqual([*view.page().chooseFiles(mode, [''], kinds)], [])
    timer.stop()
    self.assertEqual(len(closed), 3)
    for kind in ('', 'x', '*', 'a*'):
      with self.assertRaises(ValueError):
        view.page().chooseFiles(mode, [''], [kind])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT BELONGS TO A PAGE # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_settings_and_scripts(self) -> None:
    """Those of a page go with it, and those of a profile with that."""
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineSettings
    from cutienator.QtWebEngineWidgets import QWebEngineView
    word = QWebEngineSettings.WebAttribute.JavascriptEnabled
    profile, view = QWebEngineProfile(), QWebEngineView()
    page = QWebEnginePage(profile)
    view.setPage(page)
    settings, scripts = page.settings(), page.scripts()
    self.assertIs(view.settings(), settings)
    settings.setAttribute(word, False)
    own, both = profile.settings(), profile.scripts()
    self.assertTrue(own.testAttribute(word))
    view.setPage(QWebEnginePage(profile, view))
    self.assertFalse(settings.testAttribute(word))
    self._remove(page)
    self._refused(lambda: settings.testAttribute(word), scripts.count)
    self.assertTrue(own.testAttribute(word))
    self._remove(view)
    self._remove(profile)
    self.assertTrue(self._wait(profile.uglySide.isGone, 5))
    self._refused(lambda: own.testAttribute(word), both.toList)

  def test_a_profile_waits(self) -> None:
    """One asked to go stays until no page has it."""
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    profile, gone = QWebEngineProfile(), []
    profile.destroyed.connect(lambda *_: gone.append(True))
    first, second = QWebEnginePage(profile), QWebEnginePage(profile)
    self._remove(profile)
    self._loads(first, 'one')
    self.assertEqual(gone, [])
    self._remove(first)
    self.assertFalse(self._wait(lambda: gone, 0.3))
    self.assertIs(second.profile(), profile)
    self._remove(second)
    self.assertTrue(self._wait(lambda: gone, 5))

  def test_a_profile_that_goes_at_once(self) -> None:
    """With its parent it goes at once, and takes its pages along."""
    from cutienator.QtCore import QObject
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    from cutienator.QtWebEngineWidgets import QWebEngineView
    holder, view = QObject(), QWebEngineView()
    profile = QWebEngineProfile(holder)
    page = QWebEnginePage(profile)
    view.setPage(page)
    self._loads(page, 'one')
    self._remove(holder)
    self._refused(page.title)
    self.assertIsNot(view.page(), page)
    self._loads(view.page(), 'two')

  def test_the_profile_of_a_view(self) -> None:
    """One a view was made with stays while its page is there (P272)."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineWidgets import QWebEngineView
    profile, gone = QWebEngineProfile(), []
    profile.destroyed.connect(lambda *_: gone.append(True))
    view = QWebEngineView(profile)
    self._remove(profile)
    self.assertFalse(self._wait(lambda: gone, 0.3))
    self.assertIs(view.page().profile(), profile)
    self._loads(view.page(), 'one')
    view.back()
    with self.assertRaises(RuntimeError):
      view.layout().deleteLater()
    self._remove(view)
    self.assertTrue(self._wait(lambda: gone, 5))

  def test_a_channel_that_goes(self) -> None:
    """The page has none then, and takes another one (P272)."""
    from cutienator.QtCore import QObject
    from cutienator.QtWebChannel import QWebChannel
    from cutienator.QtWebEngineCore import QWebEnginePage
    page = QWebEnginePage()
    self._loads(page, 'one')
    for withParent in (False, True):
      channel, room = QWebChannel(), QObject()
      page.setWebChannel(channel)
      if withParent:
        channel.setParent(room)
      self._remove(room if withParent else channel)
      self.assertIsNone(page.webChannel())
      self._loads(page, 'two')

  def test_the_common_profile(self) -> None:
    """That of pages made with none named is Qt's, and stays."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    page = QWebEnginePage()
    profile = page.profile()
    self._remove(profile)
    del page
    gc.collect()
    self._wait(lambda: False, 0.1)
    other = QWebEnginePage()
    self.assertIs(other.profile(), profile)
    self._loads(other, 'three')


if __name__ == '__main__':
  main()
