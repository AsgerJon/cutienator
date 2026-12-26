"""
TestQPressureReading asks each function of QPressureReading what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QPressureReading

from tests.charon_test import CharonTest


class TestQPressureReading(CharonTest):
  """The functions of QPressureReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPressureReading()
    self.other = QPressureReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPressureReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPressureReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPressureReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPressureReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPressureReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPressureReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_pressure(self) -> None:
    """What 'pressure' answers."""
    one, other = self.one, self.other
    #  qreal QPressureReading::pressure() const
    self.assertAnswer(one.pressure(), 0.0)
    self.assertAnswer(other.pressure(), 0.0)

  def test_temperature(self) -> None:
    """What 'temperature' answers."""
    one, other = self.one, self.other
    #  qreal QPressureReading::temperature() const
    self.assertAnswer(one.temperature(), 0.0)
    self.assertAnswer(other.temperature(), 0.0)

  def test_set_pressure(self) -> None:
    """What 'setPressure' answers."""
    one, other = self.one, self.other
    #  void QPressureReading::setPressure(qreal pressure)
    one.setPressure(1.5)
    self.assertAnswer(one.pressure(), 1.5)
    other.setPressure(0.25)
    self.assertAnswer(other.pressure(), 0.25)

  def test_set_temperature(self) -> None:
    """What 'setTemperature' answers."""
    one, other = self.one, self.other
    #  void QPressureReading::setTemperature(qreal temperature)
    one.setTemperature(1.5)
    self.assertAnswer(one.temperature(), 1.5)
    other.setTemperature(0.25)
    self.assertAnswer(other.temperature(), 0.25)

  def test_made(self) -> None:
    """What a new QPressureReading answers."""
    #  QPressureReading::QPressureReading(QObject *parent)
    parent = QObject()
    made = QPressureReading(parent)
    parent2 = QObject()
    made = QPressureReading(parent2)
    made = QPressureReading()

class TestQPressureReadingOfQt(TestQPressureReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
