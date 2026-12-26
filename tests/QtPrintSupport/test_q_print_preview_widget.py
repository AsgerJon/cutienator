"""
TestQPrintPreviewWidget asks each function of QPrintPreviewWidget what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QPageLayout
from cutienator.QtPrintSupport import QPrintPreviewWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPrintPreviewWidget(CharonTest):
  """The functions of QPrintPreviewWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPrintPreviewWidget()
    self.other = QPrintPreviewWidget()

  def test_zoom_factor(self) -> None:
    """What 'zoomFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPrintPreviewWidget::zoomFactor() const
    self.assertAnswer(one.zoomFactor(), 1.0)
    self.assertAnswer(other.zoomFactor(), 1.0)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  QPageLayout::Orientation QPrintPreviewWidget::orientation() const
    self.assertAnswer(one.orientation(), QPageLayout.Orientation.Portrait)
    self.assertAnswer(other.orientation(), QPageLayout.Orientation.Portrait)

  def test_view_mode(self) -> None:
    """What 'viewMode' answers."""
    one, other = self.one, self.other
    #  ViewMode QPrintPreviewWidget::viewMode() const
    self.assertAnswer(
        one.viewMode(), QPrintPreviewWidget.ViewMode.SinglePageView)
    self.assertAnswer(
        other.viewMode(), QPrintPreviewWidget.ViewMode.SinglePageView)

  def test_zoom_mode(self) -> None:
    """What 'zoomMode' answers."""
    one, other = self.one, self.other
    #  ZoomMode QPrintPreviewWidget::zoomMode() const
    self.assertAnswer(one.zoomMode(), QPrintPreviewWidget.ZoomMode.FitInView)
    self.assertAnswer(
        other.zoomMode(), QPrintPreviewWidget.ZoomMode.FitInView)

  def test_current_page(self) -> None:
    """What 'currentPage' answers."""
    one, other = self.one, self.other
    #  int QPrintPreviewWidget::currentPage() const
    self.assertAnswer(one.currentPage(), 1)
    self.assertAnswer(other.currentPage(), 1)

  def test_set_zoom_factor(self) -> None:
    """What 'setZoomFactor' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::setZoomFactor(qreal zoomFactor)
    one.setZoomFactor(1.5)
    self.assertAnswer(one.zoomFactor(), 1.5)
    self.assertAnswer(
        one.zoomMode(), QPrintPreviewWidget.ZoomMode.CustomZoom)
    other.setZoomFactor(0.25)
    self.assertAnswer(other.zoomFactor(), 0.25)
    self.assertAnswer(
        other.zoomMode(), QPrintPreviewWidget.ZoomMode.CustomZoom)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::setOrientation(QPageLayout::Orientation
    #      orientation)
    one.setOrientation(QPageLayout.Orientation.Landscape)
    other.setOrientation(QPageLayout.Orientation.Landscape)

  def test_set_view_mode(self) -> None:
    """What 'setViewMode' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::setViewMode(ViewMode viewMode)
    one.setViewMode(QPrintPreviewWidget.ViewMode.FacingPagesView)
    self.assertAnswer(
        one.viewMode(), QPrintPreviewWidget.ViewMode.FacingPagesView)
    other.setViewMode(QPrintPreviewWidget.ViewMode.AllPagesView)
    self.assertAnswer(
        other.viewMode(), QPrintPreviewWidget.ViewMode.AllPagesView)
    self.assertAnswer(
        other.zoomMode(), QPrintPreviewWidget.ZoomMode.CustomZoom)

  def test_set_zoom_mode(self) -> None:
    """What 'setZoomMode' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::setZoomMode(ZoomMode zoomMode)
    one.setZoomMode(QPrintPreviewWidget.ZoomMode.FitToWidth)
    self.assertAnswer(
        one.zoomMode(), QPrintPreviewWidget.ZoomMode.FitToWidth)
    other.setZoomMode(QPrintPreviewWidget.ZoomMode.FitInView)

  def test_set_current_page(self) -> None:
    """What 'setCurrentPage' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::setCurrentPage(int pageNumber)
    one.setCurrentPage(2)
    other.setCurrentPage(3)

  def test_made(self) -> None:
    """What a new QPrintPreviewWidget answers."""
    #  QPrintPreviewWidget::QPrintPreviewWidget(QWidget *parent,
    #      Qt::WindowFlags flags)
    parent = QWidget()
    made = QPrintPreviewWidget(parent, Qt.WindowFlags.Window)
    parent2 = QWidget()
    made = QPrintPreviewWidget(
        parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QPrintPreviewWidget()
    parent3 = QWidget()
    made = QPrintPreviewWidget(parent3)

  def test_preview_changed(self) -> None:
    """What 'previewChanged' answers."""
    one, other = self.one, self.other
    #  void QPrintPreviewWidget::previewChanged()
    self.assertEmits(one.previewChanged, (), ())
    self.assertEmits(other.previewChanged, (), ())

class TestQPrintPreviewWidgetOfQt(TestQPrintPreviewWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
