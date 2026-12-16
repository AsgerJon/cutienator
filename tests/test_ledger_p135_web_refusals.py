"""
TestLedgerP135WebRefusals tests what QWebEnginePage and QWebEngineView refuse
since 2026-12-16 (the ledger's P135), as Qt ended the program there: a number
an enumerating class has no name for, and a page that is discarded where it
is printed or shown by another view.

The profile of these tests is off the record: nothing is written into the
folders of the user, and no page comes from a network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import time
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerP135WebRefusals(BaseTest):
  """Tests of what the web engine's page and view of widgets refuse."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      raise SkipTest('a web view needs a QApplication, and another test '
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NUMBERS WITH NO NAME # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_action(self) -> None:
    """An action past the last one is refused, and so is how many there
    are."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    page = self._page()
    view = QWebEngineView(self.profile)
    actions = QWebEnginePage.WebAction
    for ask in (page.action, view.pageAction):
      self.assertEqual(ask(actions.Back).isEnabled(), False)
      self.assertIsNone(ask(actions.NoWebAction))
      for wrong in (actions.WebActionCount, actions(5000), actions(-2)):
        with self.assertRaises(ValueError):
          ask(wrong)

  def test_save_format_and_state(self) -> None:
    """So is a format a page cannot be saved in, and a state it cannot
    have."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest
    from cutienator.QtWebEngineCore import QWebEnginePage
    page, states = self._page(), QWebEnginePage.LifecycleState
    with self.assertRaises(ValueError):
      page.save('/nowhere/x', QWebEngineDownloadRequest.SavePageFormat(99))
    with self.assertRaises(ValueError):
      page.setLifecycleState(states(3))
    self.assertIs(page.lifecycleState(), states.Active)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A DISCARDED PAGE # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_discarded_page(self) -> None:
    """It is neither printed nor given to a view, and is as before once it
    is active again."""
    from cutienator.QtGui import QPageLayout
    from cutienator.QtPrintSupport import QPrinter
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    page, states = self._page(), QWebEnginePage.LifecycleState
    view = QWebEngineView(self.profile)
    page.setLifecycleState(states.Discarded)
    for call in (lambda: page.printToPdf('/nowhere/x.pdf'),
                 lambda: page.printToPdf(print),
                 lambda: page.printToPdf(QPageLayout()),
                 lambda: view.setPage(page)):
      with self.assertRaises(RuntimeError):
        call()
    page.setLifecycleState(states.Active)
    view.setPage(page)
    self.assertIs(view.page(), page)
    page.setLifecycleState(states.Discarded)
    for call in (lambda: view.printToPdf('/nowhere/x.pdf'),
                 lambda: view.printToPdf(print),
                 lambda: view.print(QPrinter())):
      with self.assertRaises(RuntimeError):
        call()

  def test_no_printer(self) -> None:
    """'print' takes a printer, and None is none."""
    from cutienator.QtWebEngineWidgets import QWebEngineView
    with self.assertRaises(DispatchException):
      QWebEngineView(self.profile).print(None)
