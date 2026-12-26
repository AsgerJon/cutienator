"""
TestQWebEngineView asks each function of QWebEngineView what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtWebEngineCore import QWebEnginePage
from cutienator.QtWebEngineWidgets import QWebEngineView
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQWebEngineView(CharonTest):
  """The functions of QWebEngineView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineView()
    self.other = QWebEngineView()

  def test_made(self) -> None:
    """What a new QWebEngineView answers."""
    #  QWebEngineView::QWebEngineView(QWidget *parent)
    parent = QWidget()
    made = QWebEngineView(parent)
    parent2 = QWidget()
    made = QWebEngineView(parent2)
    made = QWebEngineView()

  def test_load_started(self) -> None:
    """What 'loadStarted' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::loadStarted()
    self.assertEmits(one.loadStarted, (), ())
    self.assertEmits(other.loadStarted, (), ())

  def test_load_progress(self) -> None:
    """What 'loadProgress' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::loadProgress(int progress)
    self.assertEmits(one.loadProgress, (2,), (2,))
    self.assertEmits(other.loadProgress, (3,), (3,))

  def test_load_finished(self) -> None:
    """What 'loadFinished' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::loadFinished(bool a0)
    self.assertEmits(one.loadFinished, (True,), (True,))
    self.assertEmits(other.loadFinished, (False,), (False,))

  def test_title_changed(self) -> None:
    """What 'titleChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::titleChanged(const QString &title)
    self.assertEmits(one.titleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.titleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_url_changed(self) -> None:
    """What 'urlChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::urlChanged(const QUrl &a0)
    self.assertEmits(
        one.urlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.urlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_icon_url_changed(self) -> None:
    """What 'iconUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::iconUrlChanged(const QUrl &a0)
    self.assertEmits(
        one.iconUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.iconUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_render_process_terminated(self) -> None:
    """What 'renderProcessTerminated' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::renderProcessTerminated(QWebEnginePage::RenderPro
    #      cessTerminationStatus terminationStatus, int exitCode)
    self.assertEmits(
        one.renderProcessTerminated,
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .AbnormalTerminationStatus,
            2),
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .AbnormalTerminationStatus,
            2))
    self.assertEmits(
        other.renderProcessTerminated,
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .KilledTerminationStatus,
            3),
        (
            QWebEnginePage.RenderProcessTerminationStatus
            .KilledTerminationStatus,
            3))

  def test_pdf_printing_finished(self) -> None:
    """What 'pdfPrintingFinished' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::pdfPrintingFinished(const QString &filePath, bool
    #      success)
    self.assertEmits(
        one.pdfPrintingFinished,
        ('Hello World', True),
        ('Hello World', True))
    self.assertEmits(
        other.pdfPrintingFinished, ('abcdefgh', False), ('abcdefgh', False))

  def test_print_requested(self) -> None:
    """What 'printRequested' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::printRequested()
    self.assertEmits(one.printRequested, (), ())
    self.assertEmits(other.printRequested, (), ())

  def test_print_finished(self) -> None:
    """What 'printFinished' answers."""
    one, other = self.one, self.other
    #  void QWebEngineView::printFinished(bool success)
    self.assertEmits(one.printFinished, (True,), (True,))
    self.assertEmits(other.printFinished, (False,), (False,))

class TestQWebEngineViewOfQt(TestQWebEngineView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
