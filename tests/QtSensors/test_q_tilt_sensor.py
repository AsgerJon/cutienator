"""
TestQTiltSensor asks each function of QTiltSensor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QTiltSensor

from tests.charon_test import CharonTest


class TestQTiltSensor(CharonTest):
  """The functions of QTiltSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTiltSensor()
    self.other = QTiltSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTiltSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTiltSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTiltSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTiltSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTiltSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTiltSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QTiltReading *QTiltSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QTiltSensor answers."""
    #  QTiltSensor::QTiltSensor(QObject *parent)
    parent = QObject()
    made = QTiltSensor(parent)
    parent2 = QObject()
    made = QTiltSensor(parent2)
    made = QTiltSensor()

  def test_calibrate(self) -> None:
    """What 'calibrate' answers."""
    one, other = self.one, self.other
    #  void QTiltSensor::calibrate()
    one.calibrate()
    other.calibrate()
