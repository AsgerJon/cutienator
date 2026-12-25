"""
TestQTransform asks each function of QTransform what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLine, QLineF, QPoint, QPointF, QRect, QRectF
from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication, QPainterPath, QPolygon
from cutienator.QtGui import QPolygonF, QRegion, QTransform

from tests.charon_test import CharonTest


class TestQTransform(CharonTest):
  """The functions of QTransform."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.other = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.empty = QTransform()

  def test_square_to_quad(self) -> None:
    """What 'squareToQuad' answers."""
    #  bool QTransform::squareToQuad(const QPolygonF &square, QTransform
    #      &result)
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.squareToQuad(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.squareToQuad(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.squareToQuad(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.squareToQuad(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_quad_to_square(self) -> None:
    """What 'quadToSquare' answers."""
    #  bool QTransform::quadToSquare(const QPolygonF &quad, QTransform
    #      &result)
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.quadToSquare(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.quadToSquare(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.quadToSquare(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.quadToSquare(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_quad_to_quad(self) -> None:
    """What 'quadToQuad' answers."""
    #  bool QTransform::quadToQuad(const QPolygonF &one, const QPolygonF
    #      &two, QTransform &result)
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.quadToQuad(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.quadToQuad(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    result = QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)
    self.assertAnswer(
        QTransform.quadToQuad(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    result = QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)
    self.assertAnswer(
        QTransform.quadToQuad(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            result),
        False)
    self.assertAnswer(
        result, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_from_translate(self) -> None:
    """What 'fromTranslate' answers."""
    #  QTransform QTransform::fromTranslate(qreal dx, qreal dy)
    self.assertAnswer(
        QTransform.fromTranslate(1.5, 0.25),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(
        QTransform.fromTranslate(0.25, 3.0),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))

  def test_from_scale(self) -> None:
    """What 'fromScale' answers."""
    #  QTransform QTransform::fromScale(qreal dx, qreal dy)
    self.assertAnswer(
        QTransform.fromScale(1.5, 0.25),
        QTransform(1.5, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        QTransform.fromScale(0.25, 3.0),
        QTransform(0.25, 0.0, 0.0, 0.0, 3.0, 0.0, 0.0, 0.0, 1.0))

  def test_is_affine(self) -> None:
    """What 'isAffine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isAffine() const
    self.assertAnswer(one.isAffine(), True)
    self.assertAnswer(other.isAffine(), True)
    self.assertAnswer(empty.isAffine(), True)

  def test_is_identity(self) -> None:
    """What 'isIdentity' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isIdentity() const
    self.assertAnswer(one.isIdentity(), False)
    self.assertAnswer(other.isIdentity(), False)
    self.assertAnswer(empty.isIdentity(), True)

  def test_is_invertible(self) -> None:
    """What 'isInvertible' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isInvertible() const
    self.assertAnswer(one.isInvertible(), True)
    self.assertAnswer(other.isInvertible(), True)
    self.assertAnswer(empty.isInvertible(), True)

  def test_is_scaling(self) -> None:
    """What 'isScaling' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isScaling() const
    self.assertAnswer(one.isScaling(), True)
    self.assertAnswer(other.isScaling(), True)
    self.assertAnswer(empty.isScaling(), False)

  def test_is_rotating(self) -> None:
    """What 'isRotating' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isRotating() const
    self.assertAnswer(one.isRotating(), True)
    self.assertAnswer(other.isRotating(), False)
    self.assertAnswer(empty.isRotating(), False)

  def test_is_translating(self) -> None:
    """What 'isTranslating' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QTransform::isTranslating() const
    self.assertAnswer(one.isTranslating(), True)
    self.assertAnswer(other.isTranslating(), True)
    self.assertAnswer(empty.isTranslating(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  TransformationType QTransform::type() const
    self.assertAnswer(one.type(), QTransform.TransformationType.TxShear)
    self.assertAnswer(other.type(), QTransform.TransformationType.TxScale)
    self.assertAnswer(empty.type(), QTransform.TransformationType.TxNone)

  def test_determinant(self) -> None:
    """What 'determinant' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::determinant() const
    self.assertAnswer(one.determinant(), 2.125)
    self.assertAnswer(other.determinant(), 2.0)
    self.assertAnswer(empty.determinant(), 1.0)

  def test_m11(self) -> None:
    """What 'm11' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m11() const
    self.assertAnswer(one.m11(), 1.0)
    self.assertAnswer(other.m11(), 0.5)
    self.assertAnswer(empty.m11(), 1.0)

  def test_m12(self) -> None:
    """What 'm12' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m12() const
    self.assertAnswer(one.m12(), 0.5)
    self.assertAnswer(other.m12(), 0.0)
    self.assertAnswer(empty.m12(), 0.0)

  def test_m13(self) -> None:
    """What 'm13' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m13() const
    self.assertAnswer(one.m13(), 0.0)
    self.assertAnswer(other.m13(), 0.0)
    self.assertAnswer(empty.m13(), 0.0)

  def test_m21(self) -> None:
    """What 'm21' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m21() const
    self.assertAnswer(one.m21(), -0.25)
    self.assertAnswer(other.m21(), 0.0)
    self.assertAnswer(empty.m21(), 0.0)

  def test_m22(self) -> None:
    """What 'm22' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m22() const
    self.assertAnswer(one.m22(), 2.0)
    self.assertAnswer(other.m22(), 4.0)
    self.assertAnswer(empty.m22(), 1.0)

  def test_m23(self) -> None:
    """What 'm23' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m23() const
    self.assertAnswer(one.m23(), 0.0)
    self.assertAnswer(other.m23(), 0.0)
    self.assertAnswer(empty.m23(), 0.0)

  def test_m31(self) -> None:
    """What 'm31' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m31() const
    self.assertAnswer(one.m31(), 3.0)
    self.assertAnswer(other.m31(), 10.0)
    self.assertAnswer(empty.m31(), 0.0)

  def test_m32(self) -> None:
    """What 'm32' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m32() const
    self.assertAnswer(one.m32(), -1.5)
    self.assertAnswer(other.m32(), 20.0)
    self.assertAnswer(empty.m32(), 0.0)

  def test_m33(self) -> None:
    """What 'm33' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::m33() const
    self.assertAnswer(one.m33(), 1.0)
    self.assertAnswer(other.m33(), 1.0)
    self.assertAnswer(empty.m33(), 1.0)

  def test_dx(self) -> None:
    """What 'dx' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::dx() const
    self.assertAnswer(one.dx(), 3.0)
    self.assertAnswer(other.dx(), 10.0)
    self.assertAnswer(empty.dx(), 0.0)

  def test_dy(self) -> None:
    """What 'dy' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QTransform::dy() const
    self.assertAnswer(one.dy(), -1.5)
    self.assertAnswer(other.dy(), 20.0)
    self.assertAnswer(empty.dy(), 0.0)

  def test_inverted(self) -> None:
    """What 'inverted' answers."""
    one, other = self.one, self.other
    #  QTransform QTransform::inverted(bool *invertible) const
    self.assertAnswer(
        one.inverted(),
        (
            QTransform(
                0.9411764705882353,
                -0.23529411764705882,
                0.0,
                0.11764705882352941,
                0.47058823529411764,
                -0.0,
                -2.6470588235294117,
                1.4117647058823528,
                1.0),
            True))
    self.assertAnswer(
        other.inverted(),
        (QTransform(2.0, 0.0, 0.0, 0.0, 0.25, 0.0, -20.0, -5.0, 1.0), True))

  def test_adjoint(self) -> None:
    """What 'adjoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTransform QTransform::adjoint() const
    self.assertAnswer(
        one.adjoint(),
        QTransform(2.0, -0.5, 0.0, 0.25, 1.0, -0.0, -5.625, 3.0, 2.125))
    self.assertAnswer(
        other.adjoint(),
        QTransform(4.0, 0.0, 0.0, 0.0, 0.5, 0.0, -40.0, -10.0, 2.0))
    self.assertAnswer(
        empty.adjoint(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTransform QTransform::transposed() const
    self.assertAnswer(
        one.transposed(),
        QTransform(1.0, -0.25, 3.0, 0.5, 2.0, -1.5, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transposed(),
        QTransform(0.5, 0.0, 10.0, 0.0, 4.0, 20.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        empty.transposed(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  QPoint QTransform::map(const QPoint &p) const
    self.assertAnswer(one.map(QPoint(3, -4)), QPoint(7, -8))
    self.assertAnswer(other.map(QPoint(-7, 5)), QPoint(7, 40))
    #  QPointF QTransform::map(const QPointF &p) const
    self.assertAnswer(one.map(QPointF(1.5, -2.0)), QPointF(5.0, -4.75))
    self.assertAnswer(other.map(QPointF(-0.75, 3.25)), QPointF(9.625, 33.0))
    #  QLine QTransform::map(const QLine &l) const
    self.assertAnswer(one.map(QLine(1, -2, 4, 2)), QLine(5, -5, 7, 5))
    self.assertAnswer(other.map(QLine(0, 3, -6, 5)), QLine(10, 32, 7, 40))
    #  QLineF QTransform::map(const QLineF &l) const
    self.assertAnswer(
        one.map(QLineF(1.5, -2.0, 4.5, 2.0)), QLineF(5.0, -4.75, 7.0, 4.75))
    self.assertAnswer(
        other.map(QLineF(0.25, 3.0, -1.0, 0.5)),
        QLineF(10.125, 32.0, 9.5, 22.0))
    #  QRegion QTransform::map(const QRegion &r) const
    self.assertAnswer(
        other.map(QRegion(QRect(-5, 10, 25, 15))),
        QRegion(QRect(8, 60, 12, 60)))
    #  QPolygonF QTransform::map(const QPolygonF &a) const
    self.assertAnswer(
        one.map(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [
                QPointF(4.0, 3.25),
                QPointF(31.875, 22.5),
                QPointF(11.5, 58.0)]))
    self.assertAnswer(
        other.map(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF(
            [
                QPointF(10.0, 20.0),
                QPointF(14.5, 24.0),
                QPointF(14.25, 48.0)]))
    #  QPolygon QTransform::map(const QPolygon &a) const
    self.assertAnswer(
        one.map(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])),
        QPolygon([QPoint(4, 3), QPoint(32, 22), QPoint(12, 58)]))
    self.assertAnswer(
        other.map(
            QPolygon(
                [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])),
        QPolygon(
            [
                QPoint(10, 20),
                QPoint(15, 24),
                QPoint(14, 48),
                QPoint(10, 40)]))
    #  QPainterPath QTransform::map(const QPainterPath &p) const
    given = one.map(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(5.0, -4.75))
    self.assertAnswer(given.boundingRect(), QRectF(5.0, -4.75, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(5.0, -4.75, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.map(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(12.0, 22.0))
    self.assertAnswer(given.boundingRect(), QRectF(12.0, 22.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(12.0, 22.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  void QTransform::map(int x, int y, int *tx, int *ty) const
    self.assertAnswer(one.map(2, 3), (4, 6))
    self.assertAnswer(other.map(3, 5), (12, 40))
    #  void QTransform::map(qreal x, qreal y, qreal *tx, qreal *ty) const
    self.assertAnswer(one.map(1.5, 0.25), (4.4375, -0.25))
    self.assertAnswer(other.map(0.25, 3.0), (10.125, 32.0))

  def test_map_to_polygon(self) -> None:
    """What 'mapToPolygon' answers."""
    one, other = self.one, self.other
    #  QPolygon QTransform::mapToPolygon(const QRect &r) const
    self.assertAnswer(
        one.mapToPolygon(QRect(2, 3, 40, 30)),
        QPolygon(
            [QPoint(4, 6), QPoint(44, 26), QPoint(37, 86), QPoint(-3, 66)]))
    self.assertAnswer(
        other.mapToPolygon(QRect(-5, 10, 25, 15)),
        QPolygon(
            [
                QPoint(8, 60),
                QPoint(20, 60),
                QPoint(20, 120),
                QPoint(8, 120)]))

  def test_map_rect(self) -> None:
    """What 'mapRect' answers."""
    one, other = self.one, self.other
    #  QRect QTransform::mapRect(const QRect &a0) const
    self.assertAnswer(one.mapRect(QRect(2, 3, 40, 30)), QRect(-3, 6, 47, 80))
    self.assertAnswer(
        other.mapRect(QRect(-5, 10, 25, 15)), QRect(8, 60, 13, 60))
    #  QRectF QTransform::mapRect(const QRectF &a0) const
    self.assertAnswer(
        one.mapRect(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(-3.625, 3.25, 47.625, 81.0))
    self.assertAnswer(
        other.mapRect(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(7.375, 60.0, 12.5, 60.0))

  def test_set_matrix(self) -> None:
    """What 'setMatrix' answers."""
    one, other = self.one, self.other
    #  void QTransform::setMatrix(qreal m11, qreal m12, qreal m13, qreal m21,
    #      qreal m22, qreal m23, qreal m31, qreal m32, qreal m33)
    one.setMatrix(1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        one, QTransform(1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5))
    other.setMatrix(0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(
        other, QTransform(0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5, 0.25))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTransform::operator==(const QTransform &a0) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTransform::operator!=(const QTransform &a0) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0),
        True)

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::operator*=(const QTransform &a0)
    one *= other
    self.assertAnswer(
        one, QTransform(0.5, 2.0, 0.0, -0.125, 8.0, 0.0, 11.5, 14.0, 1.0))
    other *= one
    self.assertAnswer(
        other, QTransform(0.25, 1.0, 0.0, -0.5, 32.0, 0.0, 14.0, 194.0, 1.0))
    #  QTransform &QTransform::operator*=(qreal div)
    one *= 1.5
    self.assertAnswer(
        one,
        QTransform(0.75, 3.0, 0.0, -0.1875, 12.0, 0.0, 17.25, 21.0, 1.5))
    other *= 0.25
    self.assertAnswer(
        other,
        QTransform(0.0625, 0.25, 0.0, -0.125, 8.0, 0.0, 3.5, 48.5, 0.25))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QTransform QTransform::operator*(const QTransform &o) const
    self.assertAnswer(
        one * other,
        QTransform(0.5, 2.0, 0.0, -0.125, 8.0, 0.0, 11.5, 14.0, 1.0))
    self.assertAnswer(
        other * one,
        QTransform(0.5, 0.25, 0.0, -1.0, 8.0, 0.0, 8.0, 43.5, 1.0))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::operator/=(qreal div)
    one /= 1.5
    self.assertAnswer(
        one,
        QTransform(
            0.6666666666666666,
            0.3333333333333333,
            0.0,
            -0.16666666666666666,
            1.3333333333333333,
            0.0,
            2.0,
            -1.0,
            0.6666666666666666))
    other /= 0.25
    self.assertAnswer(
        other, QTransform(2.0, 0.0, 0.0, 0.0, 16.0, 0.0, 40.0, 80.0, 4.0))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::operator+=(qreal div)
    one += 1.5
    self.assertAnswer(
        one, QTransform(2.5, 2.0, 1.5, 1.25, 3.5, 1.5, 4.5, 0.0, 2.5))
    other += 0.25
    self.assertAnswer(
        other,
        QTransform(0.75, 0.25, 0.25, 0.25, 4.25, 0.25, 10.25, 20.25, 1.25))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::operator-=(qreal div)
    one -= 1.5
    self.assertAnswer(
        one, QTransform(-0.5, -1.0, -1.5, -1.75, 0.5, -1.5, 1.5, -3.0, -0.5))
    other -= 0.25
    self.assertAnswer(
        other,
        QTransform(
            0.25, -0.25, -0.25, -0.25, 3.75, -0.25, 9.75, 19.75, 0.75))

  def test_made(self) -> None:
    """What a new QTransform answers."""
    #  QTransform::QTransform()
    self.assertAnswer(
        QTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    #  QTransform::QTransform(qreal h11, qreal h12, qreal h13, qreal h21,
    #      qreal h22, qreal h23, qreal h31, qreal h32, qreal h33)
    self.assertAnswer(
        QTransform(1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5),
        QTransform(1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(
        QTransform(0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5, 0.25),
        QTransform(0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5, 0.25))
    #  QTransform::QTransform(qreal h11, qreal h12, qreal h21, qreal h22,
    #      qreal dx, qreal dy)
    self.assertAnswer(
        QTransform(1.5, 0.25, 3.0, -2.5, 1.5, 0.25),
        QTransform(1.5, 0.25, 0.0, 3.0, -2.5, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(
        QTransform(0.25, 3.0, -2.5, 1.5, 0.25, 3.0),
        QTransform(0.25, 3.0, 0.0, -2.5, 1.5, 0.0, 0.25, 3.0, 1.0))
    #  QTransform::QTransform(const QTransform &other)
    self.assertAnswer(
        QTransform(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        QTransform(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::translate(qreal dx, qreal dy)
    self.assertAnswer(
        one.translate(1.5, 0.25),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 4.4375, -0.25, 1.0))
    self.assertAnswer(
        one, QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 4.4375, -0.25, 1.0))
    self.assertAnswer(
        other.translate(0.25, 3.0),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.125, 32.0, 1.0))
    self.assertAnswer(
        other, QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.125, 32.0, 1.0))

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::scale(qreal sx, qreal sy)
    self.assertAnswer(
        one.scale(1.5, 0.25),
        QTransform(1.5, 0.75, 0.0, -0.0625, 0.5, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        one, QTransform(1.5, 0.75, 0.0, -0.0625, 0.5, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        other.scale(0.25, 3.0),
        QTransform(0.125, 0.0, 0.0, 0.0, 12.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        other, QTransform(0.125, 0.0, 0.0, 0.0, 12.0, 0.0, 10.0, 20.0, 1.0))

  def test_shear(self) -> None:
    """What 'shear' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::shear(qreal sh, qreal sv)
    self.assertAnswer(
        one.shear(1.5, 0.25),
        QTransform(0.9375, 1.0, 0.0, 1.25, 2.75, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        one, QTransform(0.9375, 1.0, 0.0, 1.25, 2.75, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        other.shear(0.25, 3.0),
        QTransform(0.5, 12.0, 0.0, 0.125, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        other, QTransform(0.5, 12.0, 0.0, 0.125, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_rotate(self) -> None:
    """What 'rotate' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::rotate(qreal a, Qt::Axis axis, qreal
    #      distanceToPlane)
    self.assertAnswer(
        one.rotate(1.5, Qt.Axis.YAxis, 0.25),
        QTransform(
            0.6855339452810794,
            0.6568903523350176,
            -0.10470779323149261,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            0.6855339452810794,
            0.6568903523350176,
            -0.10470779323149261,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        other.rotate(0.25, Qt.Axis.ZAxis, 3.0),
        QTransform(
            0.49999524036036724,
            0.017453237138986284,
            0.0,
            -0.0021816546423732855,
            3.999961922882938,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        other,
        QTransform(
            0.49999524036036724,
            0.017453237138986284,
            0.0,
            -0.0021816546423732855,
            3.999961922882938,
            0.0,
            10.0,
            20.0,
            1.0))
    #  QTransform &QTransform::rotate(qreal a, Qt::Axis axis)
    self.assertAnswer(
        one.rotate(1.5, Qt.Axis.YAxis),
        QTransform(
            0.6852223396413781,
            0.6567035975565978,
            -0.10469747591196958,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            0.6852223396413781,
            0.6567035975565978,
            -0.10469747591196958,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        other.rotate(0.25, Qt.Axis.ZAxis),
        QTransform(
            0.4999809615320856,
            0.03490614199349574,
            0.0,
            -0.004363267749186967,
            3.999847692256685,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        other,
        QTransform(
            0.4999809615320856,
            0.03490614199349574,
            0.0,
            -0.004363267749186967,
            3.999847692256685,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        one.rotate(1.5),
        QTransform(
            0.6784432939824245,
            0.7088324582509997,
            -0.10466159870185235,
            -0.26785136100808155,
            1.982124153824281,
            0.0027406604149124224,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            0.6784432939824245,
            0.7088324582509997,
            -0.10466159870185235,
            -0.26785136100808155,
            1.982124153824281,
            0.0027406604149124224,
            3.0,
            -1.5,
            1.0))

  def test_rotate_radians(self) -> None:
    """What 'rotateRadians' answers."""
    one, other = self.one, self.other
    #  QTransform &QTransform::rotateRadians(qreal a, Qt::Axis axis, qreal
    #      distanceToPlane)
    self.assertAnswer(
        one.rotateRadians(1.5, Qt.Axis.YAxis, 0.25),
        QTransform(
            -11.89920263758095,
            6.020338520458178,
            -3.989979946416218,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            -11.89920263758095,
            6.020338520458178,
            -3.989979946416218,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        other.rotateRadians(0.25, Qt.Axis.ZAxis, 3.0),
        QTransform(
            0.48445621085532237,
            0.9896158370180917,
            0.0,
            -0.12370197962726147,
            3.875649686842579,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        other,
        QTransform(
            0.48445621085532237,
            0.9896158370180917,
            0.0,
            -0.12370197962726147,
            3.875649686842579,
            0.0,
            10.0,
            20.0,
            1.0))
    #  QTransform &QTransform::rotateRadians(qreal a, Qt::Axis axis)
    self.assertAnswer(
        one.rotateRadians(1.5, Qt.Axis.YAxis),
        QTransform(
            -0.8446386452529926,
            0.42732307432627353,
            -0.28321413231758996,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            -0.8446386452529926,
            0.42732307432627353,
            -0.28321413231758996,
            -0.25,
            2.0,
            0.0,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        other.rotateRadians(0.25, Qt.Axis.ZAxis),
        QTransform(
            0.4387912809451863,
            1.917702154416812,
            0.0,
            -0.2397127693021015,
            3.5103302475614906,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        other,
        QTransform(
            0.4387912809451863,
            1.917702154416812,
            0.0,
            -0.2397127693021015,
            3.5103302475614906,
            0.0,
            10.0,
            20.0,
            1.0))
    self.assertAnswer(
        one.rotateRadians(1.5),
        QTransform(
            -0.3091211208366099,
            2.0252176116939893,
            -0.020033775192892855,
            0.8248385137149749,
            -0.2847782209652837,
            0.2825046771222133,
            3.0,
            -1.5,
            1.0))
    self.assertAnswer(
        one,
        QTransform(
            -0.3091211208366099,
            2.0252176116939893,
            -0.020033775192892855,
            0.8248385137149749,
            -0.2847782209652837,
            0.2825046771222133,
            3.0,
            -1.5,
            1.0))

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QTransform::reset()
    one.reset()
    self.assertAnswer(
        one, QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    other.reset()
    self.assertAnswer(
        other, QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    empty.reset()
    self.assertAnswer(
        empty, QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
