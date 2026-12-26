"""
TestAskedAsQtDoes has what a page asks for go to a program the way it goes
for objects Qt made itself, prints a page and a frame for a function of
JavaScript and for nobody, and lets a page see a screen. By hand: Qt alone
makes what a page asks with. No page comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent, QMarginsF
from cutienator.QtCore import QUrl, Qt
from cutienator.QtGui import QPageLayout, QPageRanges, QPageSize
from cutienator.QtQml import QQmlEngine
from cutienator.QtWidgets import QApplication
from cutienator.cute import EldritchError
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

HOME = QUrl('https://charon.test/a')
PAGE = '<!doctype html><title>hay</title><p>needle</p>'


class TestAskedAsQtDoes(AskedThroughCpp):
  """An interceptor, a handler, and printing."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a profile that writes nothing down; see
    'test_pages'."""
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
      raise SkipTest('a web page needs a QApplication')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def page(self) -> Any:
    """Gives a page that has loaded."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, done = QWebEnginePage(self.profile), []
    one.loadFinished.connect(done.append)
    one.setHtml(PAGE, HOME)
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [True])
    one.setVisible(True)
    return one

  def test_stopped(self) -> None:
    """What a page wants goes through C++ to another one that stops it."""
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    base, seen = QWebEngineUrlRequestInterceptor, []  # type: Any
    stopped, there = [], 'https://charon.test/b'  # type: Any

    def stop(info: Any) -> None:
      """Stops all that goes out."""
      seen.append(info.requestUrl().toString())
      info.block(info.requestUrl().scheme() == 'https')

    other = written(base, interceptRequest=stop)()

    class Wall(base):
      """Hands it to the other one."""

      def interceptRequest(self, info: Any) -> None:
        """Asks it as Qt does."""
        with asQts(other):
          base.interceptRequest(other, info)
        stopped.append((info.requestUrl().toString(), info.changed()))

    wall, one, done = Wall(), self.page(), []
    self.profile.setUrlRequestInterceptor(wall)
    self.addCleanup(self.profile.setUrlRequestInterceptor, None)
    one.loadFinished.connect(done.append)
    one.load(QUrl(there))
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [False])
    #  The page before it may want its picture on the way.
    self.assertIn(there, seen)
    self.assertIn((there, True), stopped)

  def test_made_by_qt_alone(self) -> None:
    """What is loaded into a file is handed out by Qt, and never made."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest
    with self.assertRaises(EldritchError):
      QWebEngineDownloadRequest(None)

  def test_handler(self) -> None:
    """What a page asks of a scheme goes through C++ to another handler,
    which has the page find nothing."""
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestJob
    from cutienator.QtWebEngineCore import QWebEngineUrlSchemeHandler
    base, seen, handed = QWebEngineUrlSchemeHandler, [], []  # type: Any

    def answer(job: Any) -> None:
      """Says that there is nothing."""
      seen.append((job.uglySide.getAddress(), job.requestUrl().toString()))
      job.fail(QWebEngineUrlRequestJob.Error.UrlNotFound)

    other = written(base, requestStarted=answer)()

    class First(base):
      """Hands it to the other one."""

      def requestStarted(self, job: Any) -> None:
        """Asks it as Qt does."""
        handed.append((job.uglySide.getAddress(), 'hay:needle'))
        with asQts(other):
          base.requestStarted(other, job)

    first, one, done = First(), self.page(), []
    self.profile.installUrlSchemeHandler(b'hay', first)
    self.addCleanup(self.profile.removeUrlSchemeHandler, first)
    one.loadFinished.connect(done.append)
    one.load(QUrl('hay:needle'))
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [False])
    self.assertEqual(len(seen), 1)
    self.assertEqual(seen, handed)

  def test_printed_for_a_script(self) -> None:
    """A frame hands its PDF to a function of JavaScript."""
    engine = QQmlEngine()
    engine.evaluate('var got = [];')
    take = engine.evaluate(
        '(pdf => { got.push(String.fromCharCode('
        '...new Uint8Array(pdf).slice(0, 5))); })')
    self.assertTrue(take.isCallable())
    one = self.page()
    #  Qt asks for the engine of the page, as one of QML has it.
    QQmlEngine.setContextForObject(one, engine.rootContext())
    one.mainFrame().printToPdf(take)
    self.until(
        lambda: engine.evaluate('got.length').toInt() == 1, 60.0)
    self.assertEqual(engine.evaluate('got[0]').toString(), '%PDF-')

  def test_printed_for_nobody(self) -> None:
    """With nobody who takes it Qt prints all the same, and goes on."""
    one, heard = self.page(), []  # type: Any
    one.pdfPrintingFinished.connect(lambda *args: heard.append(args))
    paper = QPageLayout(
        QPageSize(QPageSize.PageSizeId.A5), QPageLayout.Orientation.Portrait,
        QMarginsF())
    for print_ in (
        lambda: one.printToPdf(paper, QPageRanges.fromString('1')),
        lambda: one.mainFrame().printToPdf()):
      got = []  # type: List[int]
      print_()
      #  Qt prints one at a time: who asks beside it is given nothing, and
      #  so the one for nobody was begun.
      one.printToPdf(lambda pdf: got.append(pdf.size()), paper)
      self.until(lambda: got, 60.0)
      self.assertEqual(got, [0])

      def again() -> bool:
        """Prints once more, until the other one is done."""
        if got and got[-1] == 0:
          del got[:]
          one.printToPdf(lambda pdf: got.append(pdf.size()), paper)
        return bool(got) and got[-1] > 200

      self.until(again, 60.0)
    self.assertEqual(heard, [])

  def test_told_that_it_goes(self) -> None:
    """A page says that it is to go, before it does."""
    one, told = self.page(), []
    one._q_aboutToDelete.connect(lambda: told.append('going'))
    one.destroyed.connect(lambda: told.append('gone'))
    one._q_aboutToDelete.emit()
    self.assertEqual(told, ['going'])
    one.deleteLater()
    #  Outside of a loop that runs, Qt deletes only what it is told to.
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)
    self.assertEqual(told, ['going', 'going', 'gone'])
