"""
TestQScatterDataItem asks each function of QScatterDataItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGraphs import QScatterDataItem
from cutienator.QtGui import QGuiApplication, QQuaternion, QVector3D

from tests.charon_test import CharonTest


class TestQScatterDataItem(CharonTest):
  """The functions of QScatterDataItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScatterDataItem()
    self.other = QScatterDataItem()

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QScatterDataItem::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QScatterDataItem::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  float QScatterDataItem::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  float QScatterDataItem::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  float QScatterDataItem::z() const
    self.assertAnswer(one.z(), 0.0)
    self.assertAnswer(other.z(), 0.0)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QScatterDataItem::setPosition(QVector3D pos)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(one.z(), 0.5)
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.z(), 1.0)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QScatterDataItem::setRotation(const QQuaternion &rot)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QScatterDataItem::setX(float value)
    one.setX(1.5)
    self.assertAnswer(one.position(), QVector3D(1.5, 0.0, 0.0))
    self.assertAnswer(one.x(), 1.5)
    other.setX(0.25)
    self.assertAnswer(other.position(), QVector3D(0.25, 0.0, 0.0))
    self.assertAnswer(other.x(), 0.25)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QScatterDataItem::setY(float value)
    one.setY(1.5)
    self.assertAnswer(one.position(), QVector3D(0.0, 1.5, 0.0))
    self.assertAnswer(one.y(), 1.5)
    other.setY(0.25)
    self.assertAnswer(other.position(), QVector3D(0.0, 0.25, 0.0))
    self.assertAnswer(other.y(), 0.25)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QScatterDataItem::setZ(float value)
    one.setZ(1.5)
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 1.5))
    self.assertAnswer(one.z(), 1.5)
    other.setZ(0.25)
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.25))
    self.assertAnswer(other.z(), 0.25)

  def test_made(self) -> None:
    """What a new QScatterDataItem answers."""
    one, other = self.one, self.other
    #  QScatterDataItem::QScatterDataItem()
    made = QScatterDataItem()
    #  QScatterDataItem::QScatterDataItem(QVector3D position)
    made = QScatterDataItem(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.x(), 1.5)
    self.assertAnswer(made.y(), -2.0)
    self.assertAnswer(made.z(), 0.5)
    made = QScatterDataItem(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.y(), 3.0)
    self.assertAnswer(made.z(), 1.0)
    #  QScatterDataItem::QScatterDataItem(float x, float y, float z)
    made = QScatterDataItem(1.5, 0.25, 3.0)
    self.assertAnswer(made.position(), QVector3D(1.5, 0.25, 3.0))
    self.assertAnswer(made.x(), 1.5)
    self.assertAnswer(made.y(), 0.25)
    self.assertAnswer(made.z(), 3.0)
    made = QScatterDataItem(0.25, 3.0, -2.5)
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, -2.5))
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.y(), 3.0)
    self.assertAnswer(made.z(), -2.5)
    #  QScatterDataItem::QScatterDataItem(QVector3D position, const
    #      QQuaternion &rotation)
    made = QScatterDataItem(
        QVector3D(1.5, -2.0, 0.5), QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(made.x(), 1.5)
    self.assertAnswer(made.y(), -2.0)
    self.assertAnswer(made.z(), 0.5)
    made = QScatterDataItem(
        QVector3D(0.25, 3.0, 1.0), QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.y(), 3.0)
    self.assertAnswer(made.z(), 1.0)
    #  QScatterDataItem::QScatterDataItem(const QScatterDataItem &other)
    made = QScatterDataItem(other)
    made = QScatterDataItem(one)
