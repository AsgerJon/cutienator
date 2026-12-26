"""
TestQXYSeries asks each function of QXYSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QLineSeries, QXYSeries
from cutienator.QtCore import QByteArray, QHash, QList, QPointF, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QImage, QLinearGradient
from cutienator.QtGui import QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQXYSeries(CharonTest):
  """The functions of QXYSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineSeries()
    self.other = QLineSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QXYSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QXYSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QXYSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QXYSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(QXYSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QXYSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QXYSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_points(self) -> None:
    """What 'points' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> QXYSeries::points() const
    self.assertAnswer(one.points(), QList[QPointF]([]))
    self.assertAnswer(other.points(), QList[QPointF]([]))

  def test_points_vector(self) -> None:
    """What 'pointsVector' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> QXYSeries::pointsVector() const
    self.assertAnswer(one.pointsVector(), QList[QPointF]([]))
    self.assertAnswer(other.pointsVector(), QList[QPointF]([]))

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QXYSeries::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QXYSeries::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor())
    self.assertAnswer(other.selectedColor(), QColor())

  def test_points_visible(self) -> None:
    """What 'pointsVisible' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::pointsVisible() const
    self.assertAnswer(one.pointsVisible(), False)
    self.assertAnswer(other.pointsVisible(), False)

  def test_point_labels_format(self) -> None:
    """What 'pointLabelsFormat' answers."""
    one, other = self.one, self.other
    #  QString QXYSeries::pointLabelsFormat() const
    self.assertAnswer(one.pointLabelsFormat(), '@xPoint, @yPoint')
    self.assertAnswer(other.pointLabelsFormat(), '@xPoint, @yPoint')

  def test_point_labels_visible(self) -> None:
    """What 'pointLabelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::pointLabelsVisible() const
    self.assertAnswer(one.pointLabelsVisible(), False)
    self.assertAnswer(other.pointLabelsVisible(), False)

  def test_point_labels_color(self) -> None:
    """What 'pointLabelsColor' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::pointLabelsColor() const
    self.assertAnswer(one.pointLabelsColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.pointLabelsColor(), QColor(0, 0, 0, 255))

  def test_point_labels_clipping(self) -> None:
    """What 'pointLabelsClipping' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::pointLabelsClipping() const
    self.assertAnswer(one.pointLabelsClipping(), True)
    self.assertAnswer(other.pointLabelsClipping(), True)

  def test_selected_points(self) -> None:
    """What 'selectedPoints' answers."""
    one, other = self.one, self.other
    #  QList<int> QXYSeries::selectedPoints() const
    self.assertAnswer(one.selectedPoints(), QList[int]([]))
    self.assertAnswer(other.selectedPoints(), QList[int]([]))

  def test_light_marker(self) -> None:
    """What 'lightMarker' answers."""
    one, other = self.one, self.other
    #  const QImage &QXYSeries::lightMarker() const
    self.assertAnswer(one.lightMarker(), QImage())
    self.assertAnswer(other.lightMarker(), QImage())

  def test_selected_light_marker(self) -> None:
    """What 'selectedLightMarker' answers."""
    one, other = self.one, self.other
    #  const QImage &QXYSeries::selectedLightMarker() const
    self.assertAnswer(one.selectedLightMarker(), QImage())
    self.assertAnswer(other.selectedLightMarker(), QImage())

  def test_marker_size(self) -> None:
    """What 'markerSize' answers."""
    one, other = self.one, self.other
    #  qreal QXYSeries::markerSize() const
    self.assertAnswer(one.markerSize(), 1.39871304)
    self.assertAnswer(other.markerSize(), 1.39871304)

  def test_best_fit_line_visible(self) -> None:
    """What 'bestFitLineVisible' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::bestFitLineVisible() const
    self.assertAnswer(one.bestFitLineVisible(), False)
    self.assertAnswer(other.bestFitLineVisible(), False)

  def test_best_fit_line_pen(self) -> None:
    """What 'bestFitLinePen' answers."""
    one, other = self.one, self.other
    #  QPen QXYSeries::bestFitLinePen() const
    self.assertAnswer(
        one.bestFitLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.bestFitLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_best_fit_line_color(self) -> None:
    """What 'bestFitLineColor' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::bestFitLineColor() const
    self.assertAnswer(one.bestFitLineColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.bestFitLineColor(), QColor(0, 0, 0, 255))

  def test_point_configuration(self) -> None:
    """What 'pointConfiguration' answers."""
    one, other = self.one, self.other
    #  QHash<PointConfiguration, QVariant>
    #      QXYSeries::pointConfiguration(const int index) const
    self.assertAnswer(
        one.pointConfiguration(2),
        QHash[QXYSeries.PointConfiguration, QVariant]({}))
    self.assertAnswer(
        other.pointConfiguration(3),
        QHash[QXYSeries.PointConfiguration, QVariant]({}))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 255))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_selected_color(self) -> None:
    """What 'setSelectedColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setSelectedColor(const QColor &color)
    one.setSelectedColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedColor(), QColor(12, 34, 56, 255))
    other.setSelectedColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedColor(), QColor(200, 100, 50, 128))

  def test_set_points_visible(self) -> None:
    """What 'setPointsVisible' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointsVisible(bool visible)
    one.setPointsVisible(True)
    self.assertAnswer(one.pointsVisible(), True)
    other.setPointsVisible(False)
    one.setPointsVisible()

  def test_set_point_labels_format(self) -> None:
    """What 'setPointLabelsFormat' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointLabelsFormat(const QString &format)
    one.setPointLabelsFormat('Hello World')
    self.assertAnswer(one.pointLabelsFormat(), 'Hello World')
    other.setPointLabelsFormat('abcdefgh')
    self.assertAnswer(other.pointLabelsFormat(), 'abcdefgh')

  def test_set_point_labels_visible(self) -> None:
    """What 'setPointLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointLabelsVisible(bool visible)
    one.setPointLabelsVisible(True)
    self.assertAnswer(one.pointLabelsVisible(), True)
    other.setPointLabelsVisible(False)
    one.setPointLabelsVisible()

  def test_set_point_labels_font(self) -> None:
    """What 'setPointLabelsFont' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointLabelsFont(const QFont &font)
    one.setPointLabelsFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.pointLabelsFont(), QFont('Hello World', 12, 400, False))
    other.setPointLabelsFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.pointLabelsFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_point_labels_color(self) -> None:
    """What 'setPointLabelsColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointLabelsColor(const QColor &color)
    one.setPointLabelsColor(QColor(12, 34, 56))
    self.assertAnswer(one.pointLabelsColor(), QColor(12, 34, 56, 255))
    other.setPointLabelsColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.pointLabelsColor(), QColor(200, 100, 50, 128))

  def test_set_point_labels_clipping(self) -> None:
    """What 'setPointLabelsClipping' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointLabelsClipping(bool enabled)
    one.setPointLabelsClipping(True)
    other.setPointLabelsClipping(False)
    self.assertAnswer(other.pointLabelsClipping(), False)
    one.setPointLabelsClipping()

  def test_set_point_selected(self) -> None:
    """What 'setPointSelected' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointSelected(int index, bool selected)
    one.setPointSelected(2, True)
    other.setPointSelected(3, False)

  def test_set_light_marker(self) -> None:
    """What 'setLightMarker' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setLightMarker(const QImage &lightMarker)
    one.setLightMarker(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        one.lightMarker(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setLightMarker(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        other.lightMarker(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_selected_light_marker(self) -> None:
    """What 'setSelectedLightMarker' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setSelectedLightMarker(const QImage
    #      &selectedLightMarker)
    one.setSelectedLightMarker(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        one.selectedLightMarker(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setSelectedLightMarker(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        other.selectedLightMarker(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_marker_size(self) -> None:
    """What 'setMarkerSize' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setMarkerSize(qreal size)
    one.setMarkerSize(1.5)
    self.assertAnswer(one.markerSize(), 1.5)
    other.setMarkerSize(0.25)
    self.assertAnswer(other.markerSize(), 0.25)

  def test_set_best_fit_line_visible(self) -> None:
    """What 'setBestFitLineVisible' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setBestFitLineVisible(bool visible)
    one.setBestFitLineVisible(True)
    self.assertAnswer(one.bestFitLineVisible(), True)
    other.setBestFitLineVisible(False)
    one.setBestFitLineVisible()

  def test_set_best_fit_line_pen(self) -> None:
    """What 'setBestFitLinePen' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setBestFitLinePen(const QPen &pen)
    one.setBestFitLinePen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.bestFitLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.bestFitLineColor(), QColor(12, 34, 56, 255))
    other.setBestFitLinePen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.bestFitLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.bestFitLineColor(), QColor(200, 100, 50, 255))

  def test_set_best_fit_line_color(self) -> None:
    """What 'setBestFitLineColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setBestFitLineColor(const QColor &color)
    one.setBestFitLineColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.bestFitLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.bestFitLineColor(), QColor(12, 34, 56, 255))
    other.setBestFitLineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.bestFitLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.bestFitLineColor(), QColor(200, 100, 50, 128))

  def test_set_point_configuration(self) -> None:
    """What 'setPointConfiguration' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointConfiguration(const int index, const
    #      PointConfiguration key, const QVariant &value)
    one.setPointConfiguration(
        2, QXYSeries.PointConfiguration.Size, QVariant(5))
    other.setPointConfiguration(
        3, QXYSeries.PointConfiguration.LabelFormat, QVariant('12'))

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QXYSeries &QXYSeries::operator<<(const QPointF &point)
    one << QPointF(1.5, -2.0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, -2.0)]))
    self.assertAnswer(
        one.pointsVector(), QList[QPointF]([QPointF(1.5, -2.0)]))
    other << QPointF(-0.75, 3.25)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(-0.75, 3.25)]))
    self.assertAnswer(
        other.pointsVector(), QList[QPointF]([QPointF(-0.75, 3.25)]))
    #  QXYSeries &QXYSeries::operator<<(const QList<QPointF> &points)
    one << QList[QPointF](
        [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)])
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.pointsVector(),
        QList[QPointF](
            [
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    other << QList[QPointF](
        [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)])
    self.assertAnswer(other.count(), 4)
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.pointsVector(),
        QList[QPointF](
            [
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::append(qreal x, qreal y)
    one.append(1.5, 0.25)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, 0.25)]))
    self.assertAnswer(
        one.pointsVector(), QList[QPointF]([QPointF(1.5, 0.25)]))
    other.append(0.25, 3.0)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(0.25, 3.0)]))
    self.assertAnswer(
        other.pointsVector(), QList[QPointF]([QPointF(0.25, 3.0)]))
    #  void QXYSeries::append(const QPointF &point)
    one.append(QPointF(1.5, -2.0))
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(
        one.points(),
        QList[QPointF]([QPointF(1.5, 0.25), QPointF(1.5, -2.0)]))
    self.assertAnswer(
        one.pointsVector(),
        QList[QPointF]([QPointF(1.5, 0.25), QPointF(1.5, -2.0)]))
    other.append(QPointF(-0.75, 3.25))
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(
        other.points(),
        QList[QPointF]([QPointF(0.25, 3.0), QPointF(-0.75, 3.25)]))
    self.assertAnswer(
        other.pointsVector(),
        QList[QPointF]([QPointF(0.25, 3.0), QPointF(-0.75, 3.25)]))
    #  void QXYSeries::append(const QList<QPointF> &points)
    one.append(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(one.count(), 5)
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [
                QPointF(1.5, 0.25),
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.pointsVector(),
        QList[QPointF](
            [
                QPointF(1.5, 0.25),
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    other.append(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(other.count(), 5)
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [
                QPointF(0.25, 3.0),
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.pointsVector(),
        QList[QPointF](
            [
                QPointF(0.25, 3.0),
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::replace(qreal oldX, qreal oldY, qreal newX, qreal
    #      newY)
    one.replace(1.5, 0.25, 3.0, -2.5)
    other.replace(0.25, 3.0, -2.5, 1.5)
    #  void QXYSeries::replace(const QPointF &oldPoint, const QPointF
    #      &newPoint)
    one.replace(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    other.replace(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    #  void QXYSeries::replace(const QList<QPointF> &points)
    one.replace(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.pointsVector(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.replace(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(other.count(), 3)
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.pointsVector(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::remove(qreal x, qreal y)
    one.remove(1.5, 0.25)
    other.remove(0.25, 3.0)
    #  void QXYSeries::remove(const QPointF &point)
    one.remove(QPointF(1.5, -2.0))
    other.remove(QPointF(-0.75, 3.25))

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::insert(int index, const QPointF &point)
    one.insert(2, QPointF(1.5, -2.0))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, -2.0)]))
    self.assertAnswer(
        one.pointsVector(), QList[QPointF]([QPointF(1.5, -2.0)]))
    other.insert(3, QPointF(-0.75, 3.25))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(-0.75, 3.25)]))
    self.assertAnswer(
        other.pointsVector(), QList[QPointF]([QPointF(-0.75, 3.25)]))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clear()
    one.clear()
    other.clear()

  def test_is_point_selected(self) -> None:
    """What 'isPointSelected' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::isPointSelected(int index)
    self.assertAnswer(one.isPointSelected(2), False)
    self.assertAnswer(other.isPointSelected(3), False)
    self.assertAnswer(one.isPointSelected(5), False)
    self.assertAnswer(other.isPointSelected(7), False)

  def test_select_point(self) -> None:
    """What 'selectPoint' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectPoint(int index)
    one.selectPoint(2)
    other.selectPoint(3)

  def test_deselect_point(self) -> None:
    """What 'deselectPoint' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectPoint(int index)
    one.deselectPoint(2)
    other.deselectPoint(3)

  def test_select_all_points(self) -> None:
    """What 'selectAllPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectAllPoints()
    one.selectAllPoints()
    other.selectAllPoints()

  def test_deselect_all_points(self) -> None:
    """What 'deselectAllPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectAllPoints()
    one.deselectAllPoints()
    other.deselectAllPoints()

  def test_select_points(self) -> None:
    """What 'selectPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectPoints(const QList<int> &indexes)
    one.selectPoints(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.selectPoints(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_deselect_points(self) -> None:
    """What 'deselectPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectPoints(const QList<int> &indexes)
    one.deselectPoints(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.deselectPoints(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_toggle_selection(self) -> None:
    """What 'toggleSelection' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::toggleSelection(const QList<int> &indexes)
    one.toggleSelection(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.toggleSelection(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_clear_point_configuration(self) -> None:
    """What 'clearPointConfiguration' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clearPointConfiguration(const int index)
    one.clearPointConfiguration(2)
    other.clearPointConfiguration(3)
    #  void QXYSeries::clearPointConfiguration(const int index, const
    #      PointConfiguration key)
    one.clearPointConfiguration(2, QXYSeries.PointConfiguration.Size)
    other.clearPointConfiguration(
        3, QXYSeries.PointConfiguration.LabelFormat)

  def test_clear_points_configuration(self) -> None:
    """What 'clearPointsConfiguration' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clearPointsConfiguration()
    one.clearPointsConfiguration()
    other.clearPointsConfiguration()
    #  void QXYSeries::clearPointsConfiguration(const PointConfiguration key)
    one.clearPointsConfiguration(QXYSeries.PointConfiguration.Size)
    other.clearPointsConfiguration(QXYSeries.PointConfiguration.LabelFormat)

  def test_size_by(self) -> None:
    """What 'sizeBy' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::sizeBy(const QList<qreal> &sourceData, const qreal
    #      minSize, const qreal maxSize)
    one.sizeBy(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),
        1.5,
        0.25)
    other.sizeBy(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),
        0.25,
        3.0)

  def test_color_by(self) -> None:
    """What 'colorBy' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::colorBy(const QList<qreal> &sourceData, const
    #      QLinearGradient &gradient)
    one.colorBy(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),
        QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5)))
    other.colorBy(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),
        QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0)))
    one.colorBy(QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clicked(const QPointF &point)
    self.assertEmits(
        one.clicked, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.clicked, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::hovered(const QPointF &point, bool state)
    self.assertEmits(
        one.hovered, (QPointF(1.5, -2.0), True), (QPointF(1.5, -2.0), True))
    self.assertEmits(
        other.hovered,
        (QPointF(-0.75, 3.25), False),
        (QPointF(-0.75, 3.25), False))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pressed(const QPointF &point)
    self.assertEmits(
        one.pressed, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.pressed, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::released(const QPointF &point)
    self.assertEmits(
        one.released, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.released, (QPointF(-0.75, 3.25),), (QPointF(-0.75, 3.25),))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::doubleClicked(const QPointF &point)
    self.assertEmits(
        one.doubleClicked, (QPointF(1.5, -2.0),), (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.doubleClicked,
        (QPointF(-0.75, 3.25),),
        (QPointF(-0.75, 3.25),))

  def test_point_replaced(self) -> None:
    """What 'pointReplaced' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointReplaced(int index)
    self.assertEmits(one.pointReplaced, (2,), (2,))
    self.assertEmits(other.pointReplaced, (3,), (3,))

  def test_point_removed(self) -> None:
    """What 'pointRemoved' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointRemoved(int index)
    self.assertEmits(one.pointRemoved, (2,), (2,))
    self.assertEmits(other.pointRemoved, (3,), (3,))

  def test_point_added(self) -> None:
    """What 'pointAdded' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointAdded(int index)
    self.assertEmits(one.pointAdded, (2,), (2,))
    self.assertEmits(other.pointAdded, (3,), (3,))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_selected_color_changed(self) -> None:
    """What 'selectedColorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectedColorChanged(const QColor &color)
    self.assertEmits(
        one.selectedColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_points_replaced(self) -> None:
    """What 'pointsReplaced' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointsReplaced()
    self.assertEmits(one.pointsReplaced, (), ())
    self.assertEmits(other.pointsReplaced, (), ())

  def test_point_labels_format_changed(self) -> None:
    """What 'pointLabelsFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointLabelsFormatChanged(const QString &format)
    self.assertEmits(
        one.pointLabelsFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.pointLabelsFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_point_labels_visibility_changed(self) -> None:
    """What 'pointLabelsVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointLabelsVisibilityChanged(bool visible)
    self.assertEmits(one.pointLabelsVisibilityChanged, (True,), (True,))
    self.assertEmits(other.pointLabelsVisibilityChanged, (False,), (False,))

  def test_point_labels_font_changed(self) -> None:
    """What 'pointLabelsFontChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointLabelsFontChanged(const QFont &font)
    self.assertEmits(
        one.pointLabelsFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.pointLabelsFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_point_labels_color_changed(self) -> None:
    """What 'pointLabelsColorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointLabelsColorChanged(const QColor &color)
    self.assertEmits(
        one.pointLabelsColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.pointLabelsColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_point_labels_clipping_changed(self) -> None:
    """What 'pointLabelsClippingChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointLabelsClippingChanged(bool clipping)
    self.assertEmits(one.pointLabelsClippingChanged, (True,), (True,))
    self.assertEmits(other.pointLabelsClippingChanged, (False,), (False,))

  def test_points_removed(self) -> None:
    """What 'pointsRemoved' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointsRemoved(int index, int count)
    self.assertEmits(one.pointsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.pointsRemoved, (3, 5), (3, 5))

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::penChanged(const QPen &pen)
    self.assertEmits(
        one.penChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.penChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_selected_points_changed(self) -> None:
    """What 'selectedPointsChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectedPointsChanged()
    self.assertEmits(one.selectedPointsChanged, (), ())
    self.assertEmits(other.selectedPointsChanged, (), ())

  def test_light_marker_changed(self) -> None:
    """What 'lightMarkerChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::lightMarkerChanged(const QImage &lightMarker)
    self.assertEmits(
        one.lightMarkerChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.lightMarkerChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

  def test_selected_light_marker_changed(self) -> None:
    """What 'selectedLightMarkerChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectedLightMarkerChanged(const QImage
    #      &selectedLightMarker)
    self.assertEmits(
        one.selectedLightMarkerChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.selectedLightMarkerChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

  def test_best_fit_line_visibility_changed(self) -> None:
    """What 'bestFitLineVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::bestFitLineVisibilityChanged(bool visible)
    self.assertEmits(one.bestFitLineVisibilityChanged, (True,), (True,))
    self.assertEmits(other.bestFitLineVisibilityChanged, (False,), (False,))

  def test_best_fit_line_pen_changed(self) -> None:
    """What 'bestFitLinePenChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::bestFitLinePenChanged(const QPen &pen)
    self.assertEmits(
        one.bestFitLinePenChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.bestFitLinePenChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_best_fit_line_color_changed(self) -> None:
    """What 'bestFitLineColorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::bestFitLineColorChanged(const QColor &color)
    self.assertEmits(
        one.bestFitLineColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.bestFitLineColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_marker_size_changed(self) -> None:
    """What 'markerSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::markerSizeChanged(qreal size)
    self.assertEmits(one.markerSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.markerSizeChanged, (0.25,), (0.25,))

  def test_points_configuration(self) -> None:
    """What 'pointsConfiguration' answers."""
    one, other = self.one, self.other
    #  PointsConfigurationHash QXYSeries::pointsConfiguration() const
    self.assertAnswer(
        one.pointsConfiguration(),
        QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]({}))
    self.assertAnswer(
        other.pointsConfiguration(),
        QHash[int, QHash[QXYSeries.PointConfiguration, QVariant]]({}))

class TestQXYSeriesOfQt(TestQXYSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
