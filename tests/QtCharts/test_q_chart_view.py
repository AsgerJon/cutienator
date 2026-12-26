"""
TestQChartView asks each function of QChartView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QChart, QChartView
from cutienator.QtCore import QEvent, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QMouseEvent, QResizeEvent, QTransform
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQChartView(CharonTest):
  """The functions of QChartView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChartView()
    self.other = QChartView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QChartView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QChartView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QChartView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QChartView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QChartView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QChartView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rubber_band(self) -> None:
    """What 'rubberBand' answers."""
    one, other = self.one, self.other
    #  RubberBands QChartView::rubberBand() const
    self.assertAnswer(one.rubberBand(), QChartView.RubberBands.NoRubberBand)
    self.assertAnswer(
        other.rubberBand(), QChartView.RubberBands.NoRubberBand)

  def test_chart(self) -> None:
    """What 'chart' answers."""
    one, other = self.one, self.other
    #  QChart *QChartView::chart() const
    self.assertIs(type(one.chart()), QChart)
    self.assertIs(type(other.chart()), QChart)

  def test_set_chart(self) -> None:
    """What 'setChart' answers."""
    one, other = self.one, self.other
    #  void QChartView::setChart(QChart *chart)
    chart = QChart()
    one.setChart(chart)
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(one.isTransformed(), False)
    self.assertAnswer(one.minimumSize(), QSize(73, 73))
    self.assertAnswer(one.minimumWidth(), 73)
    self.assertAnswer(one.minimumHeight(), 73)
    chart2 = QChart()
    other.setChart(chart2)
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(other.isTransformed(), False)
    self.assertAnswer(other.minimumSize(), QSize(73, 73))
    self.assertAnswer(other.minimumWidth(), 73)
    self.assertAnswer(other.minimumHeight(), 73)

  def test_made(self) -> None:
    """What a new QChartView answers."""
    #  QChartView::QChartView(QWidget *parent)
    parent = QWidget()
    made = QChartView(parent)
    self.assertAnswer(
        made.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 50.0, 15.0, 1.0))
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QChartView(parent2)
    self.assertAnswer(
        made.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 50.0, 15.0, 1.0))
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QChartView()
    #  QChartView::QChartView(QChart *chart, QWidget *parent)
    chart3 = QChart()
    parent3 = QWidget()
    made = QChartView(chart3, parent3)
    self.assertAnswer(
        made.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 50.0, 15.0, 1.0))
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    chart4 = QChart()
    parent4 = QWidget()
    made = QChartView(chart4, parent4)
    self.assertAnswer(
        made.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 50.0, 15.0, 1.0))
    self.assertAnswer(made.maximumViewportSize(), QSize(100, 30))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    chart5 = QChart()
    made = QChartView(chart5)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QChartView::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(one.isTransformed(), False)
    self.assertAnswer(one.minimumSize(), QSize(73, 73))
    self.assertAnswer(one.minimumWidth(), 73)
    self.assertAnswer(one.minimumHeight(), 73)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(other.isTransformed(), False)
    self.assertAnswer(other.minimumSize(), QSize(73, 73))
    self.assertAnswer(other.minimumWidth(), 73)
    self.assertAnswer(other.minimumHeight(), 73)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QChartView::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QChartView::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QChartView::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_set_rubber_band(self) -> None:
    """What 'setRubberBand' answers."""
    one, other = self.one, self.other
    #  void QChartView::setRubberBand(const RubberBands &rubberBands)
    one.setRubberBand(QChartView.RubberBands.VerticalRubberBand)
    self.assertAnswer(
        one.rubberBand(), QChartView.RubberBands.VerticalRubberBand)
    self.assertEqual(len(one.children()), 5)
    other.setRubberBand(QChartView.RubberBands.ClickThroughRubberBand)
    self.assertAnswer(
        other.rubberBand(), QChartView.RubberBands.ClickThroughRubberBand)

class TestQChartViewOfQt(TestQChartView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
