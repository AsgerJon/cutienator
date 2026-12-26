"""
TestQMagnetometerReading asks each function of QMagnetometerReading what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QMagnetometerReading

from tests.charon_test import CharonTest


class TestQMagnetometerReading(CharonTest):
  """The functions of QMagnetometerReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMagnetometerReading()
    self.other = QMagnetometerReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMagnetometerReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMagnetometerReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMagnetometerReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMagnetometerReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMagnetometerReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMagnetometerReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  qreal QMagnetometerReading::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  qreal QMagnetometerReading::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  qreal QMagnetometerReading::z() const
    self.assertAnswer(one.z(), 0.0)
    self.assertAnswer(other.z(), 0.0)

  def test_calibration_level(self) -> None:
    """What 'calibrationLevel' answers."""
    one, other = self.one, self.other
    #  qreal QMagnetometerReading::calibrationLevel() const
    self.assertAnswer(one.calibrationLevel(), 0.0)
    self.assertAnswer(other.calibrationLevel(), 0.0)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QMagnetometerReading::setX(qreal x)
    one.setX(1.5)
    self.assertAnswer(one.x(), 1.5)
    other.setX(0.25)
    self.assertAnswer(other.x(), 0.25)

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QMagnetometerReading::setY(qreal y)
    one.setY(1.5)
    self.assertAnswer(one.y(), 1.5)
    other.setY(0.25)
    self.assertAnswer(other.y(), 0.25)

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QMagnetometerReading::setZ(qreal z)
    one.setZ(1.5)
    self.assertAnswer(one.z(), 1.5)
    other.setZ(0.25)
    self.assertAnswer(other.z(), 0.25)

  def test_set_calibration_level(self) -> None:
    """What 'setCalibrationLevel' answers."""
    one, other = self.one, self.other
    #  void QMagnetometerReading::setCalibrationLevel(qreal calibrationLevel)
    one.setCalibrationLevel(1.5)
    self.assertAnswer(one.calibrationLevel(), 1.5)
    other.setCalibrationLevel(0.25)
    self.assertAnswer(other.calibrationLevel(), 0.25)

  def test_made(self) -> None:
    """What a new QMagnetometerReading answers."""
    #  QMagnetometerReading::QMagnetometerReading(QObject *parent)
    parent = QObject()
    made = QMagnetometerReading(parent)
    parent2 = QObject()
    made = QMagnetometerReading(parent2)
    made = QMagnetometerReading()

class TestQMagnetometerReadingOfQt(TestQMagnetometerReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
