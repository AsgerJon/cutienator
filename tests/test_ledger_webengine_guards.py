"""
TestLedgerWebEngineGuards tests what cutienator refuses before Qt is
called, where Qt WebEngine's code (6.12, read 2026-12-20) or Chromium's
under it ends the program or fills memory for a number: a world of scripts
over 255 (Qt's words say 256, but a script keeps its world in 8 bits, and
256 became 0, the page's own; Chromium's process of the page refuses one
from 2 ** 29 up), an item of a history that is not
valid handed to 'goToItem' (Chromium ended the program), a size of icon
over 1024 dots a side or below 0 (Chromium makes a picture of that size
first, and stops the program where it cannot), and a
QWebEngineDownloadRequest made by a program, whose constructor takes the
address of an object of Qt's own as a number. The profile of these tests
is off the record: nothing is written into the folders of the user, and no
page comes from a network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import time
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerWebEngineGuards(BaseTest):
  """The guards of QtWebEngineCore, on pages of widgets."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one profile of the tests. Chromium's
    sandbox and its use of the graphics card are turned off where nothing
    says otherwise: a machine that has neither ends the program without."""
    for partName in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator.QtCore import QCoreApplication, Qt
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      shared = Qt.ApplicationAttribute.AA_ShareOpenGLContexts
      QCoreApplication.setAttribute(shared)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web page needs a QApplication, and another test '
                     'made another application')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def _page(self) -> Any:
    """Gives a new page that shows a text."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWebEngineCore import QWebEnginePage
    page, done = QWebEnginePage(self.profile), []  # type: Any, List[bool]
    page.loadFinished.connect(done.append)
    page.setHtml('<p>hej</p>')
    end = time.monotonic() + 30
    while not done and time.monotonic() < end:
      QCoreApplication.processEvents()
      time.sleep(0.005)
    self.assertEqual(done, [True])
    return page

  def test_world_of_scripts(self) -> None:
    """Every function taking a world of scripts takes one from 0 to 255,
    and refuses one above with ValueError, and one C++ cannot hold with
    OverflowError, before Qt is called."""
    from cutienator.QtWebEngineCore import QWebEngineScript
    page = self._page()
    script = QWebEngineScript()
    calls = (
        lambda world: page.runJavaScript('1', world),
        lambda world: page.runJavaScript('1', world, lambda found: None),
        lambda world: page.mainFrame().runJavaScript('1', world),
        lambda world: page.setWebChannel(None, world),
        lambda world: script.setWorldId(world),
    )
    for call in calls:
      with self.assertRaises(ValueError):
        call(256)
      with self.assertRaises(ValueError):
        call(2 ** 29)
      with self.assertRaises(OverflowError):
        call(-1)
    script.setWorldId(255)
    self.assertEqual(script.worldId(), 255)
    page.runJavaScript('1', 255)

  def test_history_item_not_valid(self) -> None:
    """'goToItem' refuses an item that is not valid, of no entry of its
    history: Chromium ended the program for it."""
    page = self._page()
    history = page.history()
    self.assertEqual(history.count(), 1)
    self.assertTrue(history.currentItem().isValid())
    for item in (history.backItem(), history.forwardItem(),
                 history.itemAt(5), history.itemAt(-1)):
      self.assertFalse(item.isValid())
      with self.assertRaises(ValueError):
        history.goToItem(item)

  def test_size_of_an_icon(self) -> None:
    """The size of an icon asked of a profile is from 0 to 1024 dots a
    side: Chromium makes the icon into a picture of that size first."""
    from cutienator.QtCore import QCoreApplication, QUrl
    found = []  # type: List[Any]
    url = QUrl('https://example.invalid/')
    for ask in (self.profile.requestIconForPageURL,
                self.profile.requestIconForIconURL):
      for size in (1025, 50000, -1):
        with self.assertRaises(ValueError):
          ask(url, size, lambda *given: found.append(given))
      with self.assertRaises(OverflowError):
        ask(url, 2 ** 31, lambda *given: found.append(given))
      ask(url, 32, lambda *given: found.append(given))
      ask(url, 0, lambda *given: found.append(given))
    end = time.monotonic() + 10
    while len(found) < 4 and time.monotonic() < end:
      QCoreApplication.processEvents()
      time.sleep(0.005)
    self.assertEqual(len(found), 4)

  def test_download_request_eldritch(self) -> None:
    """A program cannot make a QWebEngineDownloadRequest: its constructor
    takes the address of Qt's own private object as a number."""
    from cutienator.cute import EldritchError
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest
    self.assertTrue(QWebEngineDownloadRequest.isEldritch())
    for given in (0, None, 12345):
      with self.assertRaises(EldritchError):
        QWebEngineDownloadRequest(given)
