"""
TestQAmbientTemperatureSensor asks each function of QAmbientTemperatureSensor
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QAmbientTemperatureSensor

from tests.charon_test import CharonTest


class TestQAmbientTemperatureSensor(CharonTest):
  """The functions of QAmbientTemperatureSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAmbientTemperatureSensor()
    self.other = QAmbientTemperatureSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAmbientTemperatureSensor::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAmbientTemperatureSensor.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAmbientTemperatureSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAmbientTemperatureSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAmbientTemperatureSensor.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAmbientTemperatureSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QAmbientTemperatureReading *QAmbientTemperatureSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QAmbientTemperatureSensor answers."""
    #  QAmbientTemperatureSensor::QAmbientTemperatureSensor(QObject *parent)
    parent = QObject()
    made = QAmbientTemperatureSensor(parent)
    parent2 = QObject()
    made = QAmbientTemperatureSensor(parent2)
    made = QAmbientTemperatureSensor()
