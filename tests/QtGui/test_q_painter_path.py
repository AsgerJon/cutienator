"""
TestQPainterPath asks each function of QPainterPath what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QPointF, QRect, QRectF, Qt
from cutienator.QtGui import QFont, QGuiApplication, QPainterPath, QPolygonF
from cutienator.QtGui import QRegion, QTransform

from tests.charon_test import CharonTest


class TestQPainterPath(CharonTest):
  """The functions of QPainterPath."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPainterPath(QPointF(1.5, -2.0))
    self.other = QPainterPath(QPointF(4.0, 0.5))

  def test_capacity(self) -> None:
    """What 'capacity' answers."""
    one, other = self.one, self.other
    #  int QPainterPath::capacity() const
    self.assertAnswer(one.capacity(), 1)
    self.assertAnswer(other.capacity(), 1)

  def test_current_position(self) -> None:
    """What 'currentPosition' answers."""
    one, other = self.one, self.other
    #  QPointF QPainterPath::currentPosition() const
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(other.currentPosition(), QPointF(4.0, 0.5))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::contains(const QPointF &pt) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)
    #  bool QPainterPath::contains(const QRectF &rect) const
    self.assertAnswer(one.contains(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    self.assertAnswer(other.contains(QRectF(-5.25, 10.0, 25.0, 15.0)), False)
    self.assertAnswer(one.contains(QRectF(20.0, 8.5, 12.25, 60.0)), False)
    self.assertAnswer(other.contains(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    #  bool QPainterPath::contains(const QPainterPath &p) const
    self.assertAnswer(one.contains(other), False)
    self.assertAnswer(other.contains(one), False)
    self.assertAnswer(one.contains(one), False)
    self.assertAnswer(
        other.contains(QPainterPath(QPointF(1.5, -2.0))), False)

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::intersects(const QRectF &rect) const
    self.assertAnswer(one.intersects(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    self.assertAnswer(
        other.intersects(QRectF(-5.25, 10.0, 25.0, 15.0)), False)
    self.assertAnswer(one.intersects(QRectF(20.0, 8.5, 12.25, 60.0)), False)
    self.assertAnswer(other.intersects(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    #  bool QPainterPath::intersects(const QPainterPath &p) const
    self.assertAnswer(one.intersects(other), False)
    self.assertAnswer(other.intersects(one), False)
    self.assertAnswer(one.intersects(one), False)
    self.assertAnswer(
        other.intersects(QPainterPath(QPointF(1.5, -2.0))), False)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::translated(qreal dx, qreal dy) const
    given = one.translated(1.5, 0.25)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(3.0, -1.75))
    self.assertAnswer(given.boundingRect(), QRectF(3.0, -1.75, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(3.0, -1.75, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.translated(0.25, 3.0)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.25, 3.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.25, 3.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.25, 3.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPainterPath QPainterPath::translated(const QPointF &offset) const
    given = one.translated(QPointF(1.5, -2.0))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(3.0, -4.0))
    self.assertAnswer(given.boundingRect(), QRectF(3.0, -4.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(3.0, -4.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.translated(QPointF(-0.75, 3.25))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(3.25, 3.75))
    self.assertAnswer(given.boundingRect(), QRectF(3.25, 3.75, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(3.25, 3.75, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPainterPath::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))

  def test_control_point_rect(self) -> None:
    """What 'controlPointRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPainterPath::controlPointRect() const
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))

  def test_fill_rule(self) -> None:
    """What 'fillRule' answers."""
    one, other = self.one, self.other
    #  Qt::FillRule QPainterPath::fillRule() const
    self.assertAnswer(one.fillRule(), Qt.FillRule.OddEvenFill)
    self.assertAnswer(other.fillRule(), Qt.FillRule.OddEvenFill)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_to_reversed(self) -> None:
    """What 'toReversed' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::toReversed() const
    given = one.toReversed()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.toReversed()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_to_subpath_polygons(self) -> None:
    """What 'toSubpathPolygons' answers."""
    one, other = self.one, self.other
    #  QList<QPolygonF> QPainterPath::toSubpathPolygons(const QTransform
    #      &matrix) const
    self.assertAnswer(
        one.toSubpathPolygons(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QList[QPolygonF]([]))
    self.assertAnswer(
        other.toSubpathPolygons(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QList[QPolygonF]([]))
    self.assertAnswer(one.toSubpathPolygons(), QList[QPolygonF]([]))

  def test_to_fill_polygons(self) -> None:
    """What 'toFillPolygons' answers."""
    one, other = self.one, self.other
    #  QList<QPolygonF> QPainterPath::toFillPolygons(const QTransform
    #      &matrix) const
    self.assertAnswer(
        one.toFillPolygons(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QList[QPolygonF]([]))
    self.assertAnswer(
        other.toFillPolygons(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QList[QPolygonF]([]))
    self.assertAnswer(one.toFillPolygons(), QList[QPolygonF]([]))

  def test_to_fill_polygon(self) -> None:
    """What 'toFillPolygon' answers."""
    one, other = self.one, self.other
    #  QPolygonF QPainterPath::toFillPolygon(const QTransform &matrix) const
    self.assertAnswer(
        one.toFillPolygon(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QPolygonF([]))
    self.assertAnswer(
        other.toFillPolygon(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QPolygonF([]))
    self.assertAnswer(one.toFillPolygon(), QPolygonF([]))

  def test_element_count(self) -> None:
    """What 'elementCount' answers."""
    one, other = self.one, self.other
    #  int QPainterPath::elementCount() const
    self.assertAnswer(one.elementCount(), 1)
    self.assertAnswer(other.elementCount(), 1)

  def test_is_caching_enabled(self) -> None:
    """What 'isCachingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::isCachingEnabled() const
    self.assertAnswer(one.isCachingEnabled(), False)
    self.assertAnswer(other.isCachingEnabled(), False)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPath::length() const
    self.assertAnswer(one.length(), 0.0)
    self.assertAnswer(other.length(), 0.0)

  def test_percent_at_length(self) -> None:
    """What 'percentAtLength' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPath::percentAtLength(qreal len) const
    self.assertAnswer(one.percentAtLength(1.5), 0.0)
    self.assertAnswer(other.percentAtLength(0.25), 0.0)

  def test_point_at_percent(self) -> None:
    """What 'pointAtPercent' answers."""
    one, other = self.one, self.other
    #  QPointF QPainterPath::pointAtPercent(qreal t) const
    self.assertAnswer(one.pointAtPercent(1.5), QPointF(0.0, 0.0))
    self.assertAnswer(other.pointAtPercent(0.25), QPointF(4.0, 0.5))

  def test_angle_at_percent(self) -> None:
    """What 'angleAtPercent' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPath::angleAtPercent(qreal t) const
    self.assertAnswer(one.angleAtPercent(1.5), 0.0)
    self.assertAnswer(other.angleAtPercent(0.25), 0.0)

  def test_slope_at_percent(self) -> None:
    """What 'slopeAtPercent' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPath::slopeAtPercent(qreal t) const
    self.assertAnswer(one.slopeAtPercent(1.5), 0.0)
    self.assertAnswer(other.slopeAtPercent(0.25), 0.0)

  def test_trimmed(self) -> None:
    """What 'trimmed' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::trimmed(qreal fromFraction, qreal
    #      toFraction, qreal offset) const
    given = one.trimmed(1.5, 0.25, 3.0)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.trimmed(0.25, 3.0, -2.5)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = one.trimmed(1.5, 0.25)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::united(const QPainterPath &r) const
    given = one.united(other)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.united(one)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::intersected(const QPainterPath &r) const
    given = one.intersected(other)
    self.assertIs(type(given), QPainterPath)
    given = other.intersected(one)
    self.assertIs(type(given), QPainterPath)

  def test_subtracted(self) -> None:
    """What 'subtracted' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::subtracted(const QPainterPath &r) const
    given = one.subtracted(other)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.subtracted(one)
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_simplified(self) -> None:
    """What 'simplified' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::simplified() const
    given = one.simplified()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.simplified()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_set_fill_rule(self) -> None:
    """What 'setFillRule' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::setFillRule(Qt::FillRule fillRule)
    one.setFillRule(Qt.FillRule.WindingFill)
    self.assertAnswer(one.fillRule(), Qt.FillRule.WindingFill)
    other.setFillRule(Qt.FillRule.WindingFill)
    self.assertAnswer(other.fillRule(), Qt.FillRule.WindingFill)

  def test_set_caching_enabled(self) -> None:
    """What 'setCachingEnabled' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::setCachingEnabled(bool enabled)
    one.setCachingEnabled(True)
    self.assertAnswer(one.isCachingEnabled(), True)
    other.setCachingEnabled(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::operator==(const QPainterPath &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPainterPath(QPointF(1.5, -2.0)), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QPainterPath::operator!=(const QPainterPath &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPainterPath(QPointF(1.5, -2.0)), True)

  def test_and(self) -> None:
    """What 'operator&' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::operator&(const QPainterPath &other) const
    given = one & other
    self.assertIs(type(given), QPainterPath)
    given = other & one
    self.assertIs(type(given), QPainterPath)

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::operator|(const QPainterPath &other) const
    given = one | other
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other | one
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::operator+(const QPainterPath &other) const
    given = one + other
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other + one
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPath::operator-(const QPainterPath &other) const
    given = one - other
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other - one
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_iand(self) -> None:
    """What 'operator&=' answers."""
    one, other = self.one, self.other
    #  QPainterPath &QPainterPath::operator&=(const QPainterPath &other)
    one &= other
    self.assertAnswer(one.capacity(), 0)
    self.assertAnswer(one.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(one.elementCount(), 0)
    other &= one
    self.assertAnswer(other.capacity(), 0)
    self.assertAnswer(other.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.elementCount(), 0)

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QPainterPath &QPainterPath::operator|=(const QPainterPath &other)
    one |= other
    self.assertAnswer(one.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(one.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    other |= one

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QPainterPath &QPainterPath::operator+=(const QPainterPath &other)
    one += other
    self.assertAnswer(one.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(one.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    other += one

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QPainterPath &QPainterPath::operator-=(const QPainterPath &other)
    one -= other
    other -= one

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QPainterPath &a1)
    self.assertAnswer(self.written(one), QByteArray(b'\x00\x00\x00\x00'))
    self.assertAnswer(self.written(other), QByteArray(b'\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QPainterPath answers."""
    one, other = self.one, self.other
    #  QPainterPath::QPainterPath()
    made = QPainterPath()
    self.assertAnswer(made.capacity(), 0)
    self.assertAnswer(made.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(made.controlPointRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(made.elementCount(), 0)
    #  QPainterPath::QPainterPath(const QPointF &startPoint)
    made = QPainterPath(QPointF(1.5, -2.0))
    made = QPainterPath(QPointF(-0.75, 3.25))
    self.assertAnswer(made.currentPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.boundingRect(), QRectF(-0.75, 3.25, 0.0, 0.0))
    self.assertAnswer(made.controlPointRect(), QRectF(-0.75, 3.25, 0.0, 0.0))
    #  QPainterPath::QPainterPath(const QPainterPath &other)
    made = QPainterPath(other)
    self.assertAnswer(made.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(made.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(made.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    made = QPainterPath(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::swap(QPainterPath &other)
    one.swap(other)
    self.assertAnswer(one.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(one.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::clear()
    one.clear()
    self.assertAnswer(one.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    other.clear()
    self.assertAnswer(other.currentPosition(), QPointF(0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_reserve(self) -> None:
    """What 'reserve' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::reserve(int size)
    one.reserve(2)
    self.assertAnswer(one.capacity(), 2)
    other.reserve(3)
    self.assertAnswer(other.capacity(), 3)

  def test_close_subpath(self) -> None:
    """What 'closeSubpath' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::closeSubpath()
    one.closeSubpath()
    other.closeSubpath()

  def test_move_to(self) -> None:
    """What 'moveTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::moveTo(const QPointF &p)
    one.moveTo(QPointF(1.5, -2.0))
    other.moveTo(QPointF(-0.75, 3.25))
    self.assertAnswer(other.currentPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.boundingRect(), QRectF(-0.75, 3.25, 0.0, 0.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-0.75, 3.25, 0.0, 0.0))
    #  void QPainterPath::moveTo(qreal x, qreal y)
    one.moveTo(1.5, 0.25)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 0.25, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, 0.25, 0.0, 0.0))
    other.moveTo(0.25, 3.0)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.25, 3.0, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(0.25, 3.0, 0.0, 0.0))

  def test_line_to(self) -> None:
    """What 'lineTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::lineTo(const QPointF &p)
    one.lineTo(QPointF(1.5, -2.0))
    other.lineTo(QPointF(-0.75, 3.25))
    self.assertAnswer(other.capacity(), 4)
    self.assertAnswer(other.currentPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.boundingRect(), QRectF(-0.75, 0.5, 4.75, 2.75))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-0.75, 0.5, 4.75, 2.75))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 2)
    self.assertAnswer(other.length(), 5.488624600025037)
    #  void QPainterPath::lineTo(qreal x, qreal y)
    one.lineTo(1.5, 0.25)
    self.assertAnswer(one.capacity(), 4)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.0, 0.0, 2.25))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, -2.0, 0.0, 2.25))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 2)
    self.assertAnswer(one.length(), 2.25)
    other.lineTo(0.25, 3.0)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.elementCount(), 3)
    self.assertAnswer(other.length(), 6.519401006429453)

  def test_arc_move_to(self) -> None:
    """What 'arcMoveTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::arcMoveTo(const QRectF &rect, qreal angle)
    one.arcMoveTo(QRectF(1.5, 2.0, 40.0, 30.5), 1.5)
    self.assertAnswer(
        one.currentPosition(), QPointF(41.49321381433982, 16.84881811833525))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(41.49321381433982, 16.84881811833525, 0.0, 0.0))
    self.assertAnswer(
        one.controlPointRect(),
        QRectF(41.49321381433982, 16.84881811833525, 0.0, 0.0))
    other.arcMoveTo(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(19.749882269494822, 17.467099538307053))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(19.749882269494822, 17.467099538307053, 0.0, 0.0))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(19.749882269494822, 17.467099538307053, 0.0, 0.0))
    #  void QPainterPath::arcMoveTo(qreal x, qreal y, qreal w, qreal h, qreal
    #      angle)
    one.arcMoveTo(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(4.4994910360754865, -0.9671162392078072))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(4.4994910360754865, -0.9671162392078072, 0.0, 0.0))
    self.assertAnswer(
        one.controlPointRect(),
        QRectF(4.4994910360754865, -0.9671162392078072, 0.0, 0.0))
    other.arcMoveTo(0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(-2.2499882269494824, 3.7467099538307056))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(-2.2499882269494824, 3.7467099538307056, 0.0, 0.0))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(-2.2499882269494824, 3.7467099538307056, 0.0, 0.0))

  def test_arc_to(self) -> None:
    """What 'arcTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::arcTo(const QRectF &rect, qreal startAngle, qreal
    #      arcLength)
    one.arcTo(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25)
    self.assertAnswer(one.capacity(), 10)
    self.assertAnswer(
        one.currentPosition(), QPointF(41.49076204169111, 16.78200969380099))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(1.5, -2.0, 39.99321381433982, 18.84881811833525))
    self.assertAnswer(
        one.controlPointRect(),
        QRectF(1.5, -2.0, 39.99321381433982, 18.84881811833525))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 5)
    self.assertAnswer(one.length(), 44.279239800229526)
    other.arcTo(QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0)
    self.assertAnswer(other.capacity(), 10)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(19.730072912733203, 17.072913463484916))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(4.0, 0.5, 15.749882269494822, 16.967099538307053))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(4.0, 0.5, 15.749882269494822, 16.967099538307053))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 5)
    self.assertAnswer(other.length(), 23.545332838211564)
    #  void QPainterPath::arcTo(qreal x, qreal y, qreal w, qreal h, qreal
    #      startAngle, qreal arcLength)
    one.arcTo(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        one.currentPosition(),
        QPointF(4.499307153126834, -0.9616401388361469))
    self.assertAnswer(one.elementCount(), 9)
    self.assertAnswer(one.length(), 85.31380139209892)
    other.arcTo(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(
        other.currentPosition(),
        QPointF(-2.2480072912733204, 3.707291346348492))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(
            -2.2499882269494824,
            0.5,
            21.999870496444306,
            16.967099538307053))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(
            -2.2499882269494824,
            0.5,
            21.999870496444306,
            16.967099538307053))
    self.assertAnswer(other.elementCount(), 9)
    self.assertAnswer(other.length(), 49.28912072915688)

  def test_cubic_to(self) -> None:
    """What 'cubicTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::cubicTo(const QPointF &ctrlPt1, const QPointF
    #      &ctrlPt2, const QPointF &endPt)
    one.cubicTo(QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(one.capacity(), 4)
    self.assertAnswer(one.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(
        one.boundingRect(),
        QRectF(
            0.9674945215485757,
            -2.0,
            3.0325054784514243,
            3.2969028123887503))
    self.assertAnswer(
        one.controlPointRect(), QRectF(-0.75, -2.0, 4.75, 5.25))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 4)
    self.assertAnswer(one.length(), 6.2122958087030895)
    other.cubicTo(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0))
    self.assertAnswer(other.capacity(), 4)
    self.assertAnswer(other.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.boundingRect(), QRectF(1.5, -2.0, 2.5, 3.6454593945886797))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-0.75, -2.0, 4.75, 5.25))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 4)
    self.assertAnswer(other.length(), 6.448113526220199)
    #  void QPainterPath::cubicTo(qreal ctrlPt1x, qreal ctrlPt1y, qreal
    #      ctrlPt2x, qreal ctrlPt2y, qreal endPtx, qreal endPty)
    one.cubicTo(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(one.capacity(), 10)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(
        one.controlPointRect(), QRectF(-0.75, -2.5, 4.75, 5.75))
    self.assertAnswer(one.elementCount(), 7)
    self.assertAnswer(one.length(), 10.12653809098195)
    other.cubicTo(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(other.capacity(), 10)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(
        other.boundingRect(),
        QRectF(-0.930423375261608, -2.0, 4.930423375261608, 5.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-2.5, -2.0, 6.5, 5.25))
    self.assertAnswer(other.elementCount(), 7)
    self.assertAnswer(other.length(), 12.858006555229597)

  def test_quad_to(self) -> None:
    """What 'quadTo' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::quadTo(const QPointF &ctrlPt, const QPointF &endPt)
    one.quadTo(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(one.capacity(), 4)
    self.assertAnswer(one.currentPosition(), QPointF(-0.75, 3.25))
    self.assertAnswer(one.boundingRect(), QRectF(-0.75, -2.0, 2.25, 5.25))
    self.assertAnswer(
        one.controlPointRect(), QRectF(-0.75, -2.0, 2.25, 5.25))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 4)
    self.assertAnswer(one.length(), 5.7118298293979315)
    other.quadTo(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(other.capacity(), 4)
    self.assertAnswer(other.boundingRect(), QRectF(1.625, 0.5, 2.375, 1.375))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(
            0.8333333333333334, 0.5, 3.1666666666666665, 1.8333333333333335))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 4)
    self.assertAnswer(other.length(), 5.488624600025037)
    #  void QPainterPath::quadTo(qreal ctrlPtx, qreal ctrlPty, qreal endPtx,
    #      qreal endPty)
    one.quadTo(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.capacity(), 10)
    self.assertAnswer(one.currentPosition(), QPointF(3.0, -2.5))
    self.assertAnswer(one.boundingRect(), QRectF(-0.75, -2.5, 3.75, 5.75))
    self.assertAnswer(
        one.controlPointRect(), QRectF(-0.75, -2.5, 3.75, 5.75))
    self.assertAnswer(one.elementCount(), 7)
    self.assertAnswer(one.length(), 12.58397318776433)
    other.quadTo(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.capacity(), 10)
    self.assertAnswer(other.currentPosition(), QPointF(-2.5, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(-2.5, 0.5, 6.5, 1.5625))
    self.assertAnswer(other.controlPointRect(), QRectF(-2.5, 0.5, 6.5, 2.0))
    self.assertAnswer(other.elementCount(), 7)
    self.assertAnswer(other.length(), 12.435547467820072)

  def test_add_rect(self) -> None:
    """What 'addRect' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addRect(const QRectF &rect)
    one.addRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.capacity(), 10)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 2.0))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 5)
    self.assertAnswer(one.length(), 141.0)
    other.addRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.capacity(), 10)
    self.assertAnswer(other.currentPosition(), QPointF(-5.25, 10.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 5)
    self.assertAnswer(other.length(), 80.0)
    #  void QPainterPath::addRect(qreal x, qreal y, qreal w, qreal h)
    one.addRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 0.25))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(
        one.controlPointRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(one.elementCount(), 10)
    self.assertAnswer(one.length(), 152.0)
    other.addRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.currentPosition(), QPointF(0.25, 3.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 3.0, 25.0, 22.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.25, 3.0, 25.0, 22.0))
    self.assertAnswer(other.elementCount(), 10)
    self.assertAnswer(other.length(), 88.0)

  def test_add_ellipse(self) -> None:
    """What 'addEllipse' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addEllipse(const QRectF &rect)
    one.addEllipse(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.capacity(), 20)
    self.assertAnswer(one.currentPosition(), QPointF(41.5, 17.25))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 13)
    self.assertAnswer(one.length(), 111.35488849419934)
    other.addEllipse(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.capacity(), 20)
    self.assertAnswer(other.currentPosition(), QPointF(19.75, 17.5))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 13)
    self.assertAnswer(other.length(), 63.892945575991725)
    #  void QPainterPath::addEllipse(qreal x, qreal y, qreal w, qreal h)
    one.addEllipse(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.capacity(), 42)
    self.assertAnswer(one.currentPosition(), QPointF(4.5, -1.0))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(
        one.controlPointRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(one.elementCount(), 26)
    self.assertAnswer(one.length(), 120.0692983953173)
    other.addEllipse(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.capacity(), 42)
    self.assertAnswer(other.currentPosition(), QPointF(-2.25, 3.75))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 3.0, 25.0, 22.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.25, 3.0, 25.0, 22.0))
    self.assertAnswer(other.elementCount(), 26)
    self.assertAnswer(other.length(), 70.31712104432437)
    #  void QPainterPath::addEllipse(const QPointF &center, qreal rx, qreal
    #      ry)
    one.addEllipse(QPointF(1.5, -2.0), 1.5, 0.25)
    self.assertAnswer(one.currentPosition(), QPointF(3.0, -2.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, -2.25, 41.5, 34.75))
    self.assertAnswer(
        one.controlPointRect(), QRectF(0.0, -2.25, 41.5, 34.75))
    self.assertAnswer(one.elementCount(), 39)
    self.assertAnswer(one.length(), 126.31149270191528)
    other.addEllipse(QPointF(-0.75, 3.25), 0.25, 3.0)
    self.assertAnswer(other.currentPosition(), QPointF(-0.5, 3.25))
    self.assertAnswer(other.boundingRect(), QRectF(-5.25, 0.25, 25.0, 24.75))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.25, 0.25, 25.0, 24.75))
    self.assertAnswer(other.elementCount(), 39)
    self.assertAnswer(other.length(), 82.48104915685961)

  def test_add_polygon(self) -> None:
    """What 'addPolygon' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addPolygon(const QPolygonF &polygon)
    one.addPolygon(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(one.capacity(), 4)
    self.assertAnswer(one.currentPosition(), QPointF(15.0, 26.0))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 28.5, 24.0))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, 2.0, 28.5, 24.0))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 3)
    self.assertAnswer(one.length(), 54.82489245967659)
    other.addPolygon(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(other.capacity(), 4)
    self.assertAnswer(other.currentPosition(), QPointF(8.5, 7.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 9.0, 7.0))
    self.assertAnswer(other.controlPointRect(), QRectF(0.0, 0.0, 9.0, 7.0))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 3)
    self.assertAnswer(other.length(), 15.076182427533565)

  def test_add_text(self) -> None:
    """What 'addText' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addText(const QPointF &point, const QFont &f, const
    #      QString &text)
    one.addText(QPointF(1.5, -2.0), QFont('Hello World', 12), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.addText(QPointF(-0.75, 3.25), QFont('abcdefgh', 9, 75), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    #  void QPainterPath::addText(qreal x, qreal y, const QFont &f, const
    #      QString &text)
    one.addText(1.5, 0.25, QFont('Hello World', 12), 'Hello World')
    other.addText(0.25, 3.0, QFont('abcdefgh', 9, 75), 'abcdefgh')

  def test_add_path(self) -> None:
    """What 'addPath' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addPath(const QPainterPath &path)
    one.addPath(other)
    other.addPath(one)

  def test_add_region(self) -> None:
    """What 'addRegion' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addRegion(const QRegion &region)
    one.addRegion(QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(one.capacity(), 10)
    self.assertAnswer(one.currentPosition(), QPointF(2.0, 3.0))
    self.assertAnswer(one.boundingRect(), QRectF(2.0, 3.0, 40.0, 30.0))
    self.assertAnswer(one.controlPointRect(), QRectF(2.0, 3.0, 40.0, 30.0))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 5)
    self.assertAnswer(one.length(), 140.0)
    other.addRegion(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(other.capacity(), 10)
    self.assertAnswer(other.currentPosition(), QPointF(-5.0, 10.0))
    self.assertAnswer(other.boundingRect(), QRectF(-5.0, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.controlPointRect(), QRectF(-5.0, 10.0, 25.0, 15.0))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 5)
    self.assertAnswer(other.length(), 80.0)

  def test_add_rounded_rect(self) -> None:
    """What 'addRoundedRect' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::addRoundedRect(const QRectF &rect, qreal xRadius,
    #      qreal yRadius, Qt::SizeMode mode)
    one.addRoundedRect(
        QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25, Qt.SizeMode.RelativeSize)
    self.assertAnswer(one.capacity(), 20)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 2.038125))
    self.assertAnswer(
        one.boundingRect(), QRectF(1.5, 2.0, 39.99999999999999, 30.5))
    self.assertAnswer(one.controlPointRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.elementCount(), 17)
    self.assertAnswer(one.length(), 140.89889604980317)
    other.addRoundedRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0, Qt.SizeMode.RelativeSize)
    self.assertAnswer(other.capacity(), 20)
    self.assertAnswer(other.currentPosition(), QPointF(-5.25, 10.225))
    self.assertAnswer(
        other.boundingRect(), QRectF(-5.25, 10.0, 25.0, 15.000000000000004))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(-5.25, 10.0, 25.0, 15.000000000000004))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.elementCount(), 17)
    self.assertAnswer(other.length(), 79.91781493578218)
    one.addRoundedRect(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25)
    self.assertAnswer(one.capacity(), 42)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, 2.25))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.elementCount(), 34)
    self.assertAnswer(one.length(), 281.14109035640115)
    #  void QPainterPath::addRoundedRect(qreal x, qreal y, qreal w, qreal h,
    #      qreal xRadius, qreal yRadius, Qt::SizeMode mode)
    one.addRoundedRect(
        1.5, 0.25, 3.0, -2.5, 1.5, 0.25, Qt.SizeMode.RelativeSize)
    self.assertAnswer(one.capacity(), 84)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.246875))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(
        one.controlPointRect(), QRectF(1.5, -2.25, 40.0, 34.75))
    self.assertAnswer(one.elementCount(), 51)
    self.assertAnswer(one.length(), 292.1358807011093)
    other.addRoundedRect(
        0.25, 3.0, -2.5, 1.5, 0.25, 3.0, Qt.SizeMode.RelativeSize)
    self.assertAnswer(other.capacity(), 42)
    self.assertAnswer(other.currentPosition(), QPointF(-2.25, 3.0225))
    self.assertAnswer(
        other.boundingRect(), QRectF(-5.25, 3.0, 25.0, 22.000000000000004))
    self.assertAnswer(
        other.controlPointRect(),
        QRectF(-5.25, 3.0, 25.0, 22.000000000000004))
    self.assertAnswer(other.elementCount(), 34)
    self.assertAnswer(other.length(), 87.91260528049038)
    one.addRoundedRect(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(one.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(one.elementCount(), 66)
    self.assertAnswer(one.length(), 302.37807500770737)

  def test_connect_path(self) -> None:
    """What 'connectPath' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::connectPath(const QPainterPath &path)
    one.connectPath(other)
    other.connectPath(one)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QPainterPath::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    self.assertAnswer(one.currentPosition(), QPointF(3.0, -1.75))
    self.assertAnswer(one.boundingRect(), QRectF(3.0, -1.75, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(3.0, -1.75, 0.0, 0.0))
    other.translate(0.25, 3.0)
    self.assertAnswer(other.currentPosition(), QPointF(4.25, 3.5))
    self.assertAnswer(other.boundingRect(), QRectF(4.25, 3.5, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(4.25, 3.5, 0.0, 0.0))
    #  void QPainterPath::translate(const QPointF &offset)
    one.translate(QPointF(1.5, -2.0))
    self.assertAnswer(one.currentPosition(), QPointF(4.5, -3.75))
    self.assertAnswer(one.boundingRect(), QRectF(4.5, -3.75, 0.0, 0.0))
    self.assertAnswer(one.controlPointRect(), QRectF(4.5, -3.75, 0.0, 0.0))
    other.translate(QPointF(-0.75, 3.25))
    self.assertAnswer(other.currentPosition(), QPointF(3.5, 6.75))
    self.assertAnswer(other.boundingRect(), QRectF(3.5, 6.75, 0.0, 0.0))
    self.assertAnswer(other.controlPointRect(), QRectF(3.5, 6.75, 0.0, 0.0))
