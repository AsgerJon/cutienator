"""
TestQGraphicsScale asks each function of QGraphicsScale what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QMatrix4x4, QVector3D
from cutienator.QtWidgets import QApplication, QGraphicsScale

from tests.charon_test import CharonTest


class TestQGraphicsScale(CharonTest):
  """The functions of QGraphicsScale."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsScale()
    self.other = QGraphicsScale()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsScale::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsScale.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsScale.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsScale.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsScale.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsScale::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QVector3D QGraphicsScale::origin() const
    self.assertAnswer(one.origin(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.origin(), QVector3D(0.0, 0.0, 0.0))

  def test_x_scale(self) -> None:
    """What 'xScale' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScale::xScale() const
    self.assertAnswer(one.xScale(), 1.0)
    self.assertAnswer(other.xScale(), 1.0)

  def test_y_scale(self) -> None:
    """What 'yScale' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScale::yScale() const
    self.assertAnswer(one.yScale(), 1.0)
    self.assertAnswer(other.yScale(), 1.0)

  def test_z_scale(self) -> None:
    """What 'zScale' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScale::zScale() const
    self.assertAnswer(one.zScale(), 1.0)
    self.assertAnswer(other.zScale(), 1.0)

  def test_set_origin(self) -> None:
    """What 'setOrigin' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::setOrigin(const QVector3D &point)
    one.setOrigin(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.origin(), QVector3D(1.5, -2.0, 0.5))
    other.setOrigin(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.origin(), QVector3D(0.25, 3.0, 1.0))

  def test_set_xscale(self) -> None:
    """What 'setXScale' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::setXScale(qreal a0)
    one.setXScale(1.5)
    self.assertAnswer(one.xScale(), 1.5)
    other.setXScale(0.25)
    self.assertAnswer(other.xScale(), 0.25)

  def test_set_yscale(self) -> None:
    """What 'setYScale' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::setYScale(qreal a0)
    one.setYScale(1.5)
    self.assertAnswer(one.yScale(), 1.5)
    other.setYScale(0.25)
    self.assertAnswer(other.yScale(), 0.25)

  def test_set_zscale(self) -> None:
    """What 'setZScale' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::setZScale(qreal a0)
    one.setZScale(1.5)
    self.assertAnswer(one.zScale(), 1.5)
    other.setZScale(0.25)
    self.assertAnswer(other.zScale(), 0.25)

  def test_made(self) -> None:
    """What a new QGraphicsScale answers."""
    #  QGraphicsScale::QGraphicsScale(QObject *parent)
    parent = QObject()
    made = QGraphicsScale(parent)
    parent2 = QObject()
    made = QGraphicsScale(parent2)
    made = QGraphicsScale()

  def test_apply_to(self) -> None:
    """What 'applyTo' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::applyTo(QMatrix4x4 *matrix) const
    matrix = QMatrix4x4(
        1.0,
        0.5,
        0.0,
        2.0,
        0.0,
        2.0,
        0.25,
        1.0,
        0.0,
        0.0,
        1.5,
        3.0,
        0.0,
        0.0,
        0.0,
        1.0)
    one.applyTo(matrix)
    self.assertAnswer(
        matrix,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    matrix = QMatrix4x4(
        0.5,
        0.0,
        1.0,
        0.0,
        0.0,
        1.0,
        0.0,
        -2.0,
        -1.0,
        0.0,
        0.5,
        4.0,
        0.0,
        0.0,
        0.0,
        1.0)
    other.applyTo(matrix)
    self.assertAnswer(
        matrix,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_origin_changed(self) -> None:
    """What 'originChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::originChanged()
    self.assertEmits(one.originChanged, (), ())
    self.assertEmits(other.originChanged, (), ())

  def test_x_scale_changed(self) -> None:
    """What 'xScaleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::xScaleChanged()
    self.assertEmits(one.xScaleChanged, (), ())
    self.assertEmits(other.xScaleChanged, (), ())

  def test_y_scale_changed(self) -> None:
    """What 'yScaleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::yScaleChanged()
    self.assertEmits(one.yScaleChanged, (), ())
    self.assertEmits(other.yScaleChanged, (), ())

  def test_z_scale_changed(self) -> None:
    """What 'zScaleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::zScaleChanged()
    self.assertEmits(one.zScaleChanged, (), ())
    self.assertEmits(other.zScaleChanged, (), ())

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScale::scaleChanged()
    self.assertEmits(one.scaleChanged, (), ())
    self.assertEmits(other.scaleChanged, (), ())

class TestQGraphicsScaleOfQt(TestQGraphicsScale):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
