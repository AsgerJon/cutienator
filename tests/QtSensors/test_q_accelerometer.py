"""
TestQAccelerometer asks each function of QAccelerometer what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QAccelerometer

from tests.charon_test import CharonTest


class TestQAccelerometer(CharonTest):
  """The functions of QAccelerometer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccelerometer()
    self.other = QAccelerometer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAccelerometer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAccelerometer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAccelerometer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAccelerometer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAccelerometer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAccelerometer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_acceleration_mode(self) -> None:
    """What 'accelerationMode' answers."""
    one, other = self.one, self.other
    #  AccelerationMode QAccelerometer::accelerationMode() const
    self.assertAnswer(
        one.accelerationMode(), QAccelerometer.AccelerationMode.Combined)
    self.assertAnswer(
        other.accelerationMode(), QAccelerometer.AccelerationMode.Combined)

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QAccelerometerReading *QAccelerometer::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_set_acceleration_mode(self) -> None:
    """What 'setAccelerationMode' answers."""
    one, other = self.one, self.other
    #  void QAccelerometer::setAccelerationMode(AccelerationMode
    #      accelerationMode)
    one.setAccelerationMode(QAccelerometer.AccelerationMode.Gravity)
    self.assertAnswer(
        one.accelerationMode(), QAccelerometer.AccelerationMode.Gravity)
    other.setAccelerationMode(QAccelerometer.AccelerationMode.User)
    self.assertAnswer(
        other.accelerationMode(), QAccelerometer.AccelerationMode.User)

  def test_made(self) -> None:
    """What a new QAccelerometer answers."""
    #  QAccelerometer::QAccelerometer(QObject *parent)
    parent = QObject()
    made = QAccelerometer(parent)
    parent2 = QObject()
    made = QAccelerometer(parent2)
    made = QAccelerometer()

  def test_acceleration_mode_changed(self) -> None:
    """What 'accelerationModeChanged' answers."""
    one, other = self.one, self.other
    #  void QAccelerometer::accelerationModeChanged(AccelerationMode
    #      accelerationMode)
    self.assertEmits(
        one.accelerationModeChanged,
        (QAccelerometer.AccelerationMode.Gravity,),
        (QAccelerometer.AccelerationMode.Gravity,))
    self.assertEmits(
        other.accelerationModeChanged,
        (QAccelerometer.AccelerationMode.User,),
        (QAccelerometer.AccelerationMode.User,))
