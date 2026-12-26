"""
TestQAccelerometerReading asks each function of QAccelerometerReading what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QAccelerometerReading

from tests.charon_test import CharonTest


class TestQAccelerometerReading(CharonTest):
  """The functions of QAccelerometerReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccelerometerReading()
    self.other = QAccelerometerReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAccelerometerReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAccelerometerReading.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAccelerometerReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAccelerometerReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAccelerometerReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAccelerometerReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  qreal QAccelerometerReading::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  qreal QAccelerometerReading::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  qreal QAccelerometerReading::z() const
    self.assertAnswer(one.z(), 0.0)
    self.assertAnswer(other.z(), 0.0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QAccelerometerReading::setX(qreal x)
    one.setX(1.5)
    self.assertAnswer(one.x(), 1.5)
    other.setX(0.25)
    self.assertAnswer(other.x(), 0.25)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QAccelerometerReading::setY(qreal y)
    one.setY(1.5)
    self.assertAnswer(one.y(), 1.5)
    other.setY(0.25)
    self.assertAnswer(other.y(), 0.25)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QAccelerometerReading::setZ(qreal z)
    one.setZ(1.5)
    self.assertAnswer(one.z(), 1.5)
    other.setZ(0.25)
    self.assertAnswer(other.z(), 0.25)

  def test_made(self) -> None:
    """What a new QAccelerometerReading answers."""
    #  QAccelerometerReading::QAccelerometerReading(QObject *parent)
    parent = QObject()
    made = QAccelerometerReading(parent)
    parent2 = QObject()
    made = QAccelerometerReading(parent2)
    made = QAccelerometerReading()

class TestQAccelerometerReadingOfQt(TestQAccelerometerReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
