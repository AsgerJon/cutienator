"""
TestQSurfaceDataItem asks each function of QSurfaceDataItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGraphs import QSurfaceDataItem
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQSurfaceDataItem(CharonTest):
  """The functions of QSurfaceDataItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSurfaceDataItem(1.5, 0.25, 3.0)
    self.other = QSurfaceDataItem()

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QSurfaceDataItem::position() const
    self.assertAnswer(one.position(), QVector3D(1.5, 0.25, 3.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  float QSurfaceDataItem::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  float QSurfaceDataItem::y() const
    self.assertAnswer(one.y(), 0.25)
    self.assertAnswer(other.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  float QSurfaceDataItem::z() const
    self.assertAnswer(one.z(), 3.0)
    self.assertAnswer(other.z(), 0.0)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataItem::setPosition(QVector3D pos)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(one.z(), 0.5)
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.z(), 1.0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataItem::setX(float value)
    one.setX(1.5)
    other.setX(0.25)
    self.assertAnswer(other.position(), QVector3D(0.25, 0.0, 0.0))
    self.assertAnswer(other.x(), 0.25)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataItem::setY(float value)
    one.setY(1.5)
    self.assertAnswer(one.position(), QVector3D(1.5, 1.5, 3.0))
    self.assertAnswer(one.y(), 1.5)
    other.setY(0.25)
    self.assertAnswer(other.position(), QVector3D(0.0, 0.25, 0.0))
    self.assertAnswer(other.y(), 0.25)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QSurfaceDataItem::setZ(float value)
    one.setZ(1.5)
    self.assertAnswer(one.position(), QVector3D(1.5, 0.25, 1.5))
    self.assertAnswer(one.z(), 1.5)
    other.setZ(0.25)
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.25))
    self.assertAnswer(other.z(), 0.25)

  def test_made(self) -> None:
    """What a new QSurfaceDataItem answers."""
    one, other = self.one, self.other
    #  QSurfaceDataItem::QSurfaceDataItem()
    made = QSurfaceDataItem()
    self.assertAnswer(made.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(made.x(), 0.0)
    self.assertAnswer(made.y(), 0.0)
    self.assertAnswer(made.z(), 0.0)
    #  QSurfaceDataItem::QSurfaceDataItem(QVector3D position)
    made = QSurfaceDataItem(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.position(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.y(), -2.0)
    self.assertAnswer(made.z(), 0.5)
    made = QSurfaceDataItem(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.y(), 3.0)
    self.assertAnswer(made.z(), 1.0)
    #  QSurfaceDataItem::QSurfaceDataItem(float x, float y, float z)
    made = QSurfaceDataItem(1.5, 0.25, 3.0)
    made = QSurfaceDataItem(0.25, 3.0, -2.5)
    self.assertAnswer(made.position(), QVector3D(0.25, 3.0, -2.5))
    self.assertAnswer(made.x(), 0.25)
    self.assertAnswer(made.y(), 3.0)
    self.assertAnswer(made.z(), -2.5)
    #  QSurfaceDataItem::QSurfaceDataItem(const QSurfaceDataItem &other)
    made = QSurfaceDataItem(other)
    self.assertAnswer(made.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(made.x(), 0.0)
    self.assertAnswer(made.y(), 0.0)
    self.assertAnswer(made.z(), 0.0)
    made = QSurfaceDataItem(one)
