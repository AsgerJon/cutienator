"""
TestQGraphicsRotation asks each function of QGraphicsRotation what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QMatrix4x4, QVector3D
from cutienator.QtWidgets import QApplication, QGraphicsRotation

from tests.charon_test import CharonTest


class TestQGraphicsRotation(CharonTest):
  """The functions of QGraphicsRotation."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsRotation()
    self.other = QGraphicsRotation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsRotation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsRotation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsRotation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsRotation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsRotation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsRotation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QVector3D QGraphicsRotation::origin() const
    self.assertAnswer(one.origin(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.origin(), QVector3D(0.0, 0.0, 0.0))

  def test_angle(self) -> None:
    """What 'angle' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsRotation::angle() const
    self.assertAnswer(one.angle(), 0.0)
    self.assertAnswer(other.angle(), 0.0)

  def test_axis(self) -> None:
    """What 'axis' answers."""
    one, other = self.one, self.other
    #  QVector3D QGraphicsRotation::axis() const
    self.assertAnswer(one.axis(), QVector3D(0.0, 0.0, 1.0))
    self.assertAnswer(other.axis(), QVector3D(0.0, 0.0, 1.0))

  def test_set_origin(self) -> None:
    """What 'setOrigin' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::setOrigin(const QVector3D &point)
    one.setOrigin(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.origin(), QVector3D(1.5, -2.0, 0.5))
    other.setOrigin(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.origin(), QVector3D(0.25, 3.0, 1.0))

  def test_set_angle(self) -> None:
    """What 'setAngle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::setAngle(qreal a0)
    one.setAngle(1.5)
    self.assertAnswer(one.angle(), 1.5)
    other.setAngle(0.25)
    self.assertAnswer(other.angle(), 0.25)

  def test_set_axis(self) -> None:
    """What 'setAxis' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::setAxis(const QVector3D &axis)
    one.setAxis(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.axis(), QVector3D(1.5, -2.0, 0.5))
    other.setAxis(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.axis(), QVector3D(0.25, 3.0, 1.0))
    #  void QGraphicsRotation::setAxis(Qt::Axis axis)
    one.setAxis(Qt.Axis.YAxis)
    self.assertAnswer(one.axis(), QVector3D(0.0, 1.0, 0.0))
    other.setAxis(Qt.Axis.ZAxis)
    self.assertAnswer(other.axis(), QVector3D(0.0, 0.0, 1.0))

  def test_made(self) -> None:
    """What a new QGraphicsRotation answers."""
    #  QGraphicsRotation::QGraphicsRotation(QObject *parent)
    parent = QObject()
    made = QGraphicsRotation(parent)
    parent2 = QObject()
    made = QGraphicsRotation(parent2)
    made = QGraphicsRotation()

  def test_apply_to(self) -> None:
    """What 'applyTo' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::applyTo(QMatrix4x4 *matrix) const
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
    #  void QGraphicsRotation::originChanged()
    self.assertEmits(one.originChanged, (), ())
    self.assertEmits(other.originChanged, (), ())

  def test_angle_changed(self) -> None:
    """What 'angleChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::angleChanged()
    self.assertEmits(one.angleChanged, (), ())
    self.assertEmits(other.angleChanged, (), ())

  def test_axis_changed(self) -> None:
    """What 'axisChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsRotation::axisChanged()
    self.assertEmits(one.axisChanged, (), ())
    self.assertEmits(other.axisChanged, (), ())

class TestQGraphicsRotationOfQt(TestQGraphicsRotation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
