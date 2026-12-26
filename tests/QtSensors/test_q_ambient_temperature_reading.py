"""
TestQAmbientTemperatureReading asks each function of
QAmbientTemperatureReading what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QAmbientTemperatureReading

from tests.charon_test import CharonTest


class TestQAmbientTemperatureReading(CharonTest):
  """The functions of QAmbientTemperatureReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAmbientTemperatureReading()
    self.other = QAmbientTemperatureReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAmbientTemperatureReading::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAmbientTemperatureReading.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAmbientTemperatureReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAmbientTemperatureReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAmbientTemperatureReading.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAmbientTemperatureReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_temperature(self) -> None:
    """What 'temperature' answers."""
    one, other = self.one, self.other
    #  qreal QAmbientTemperatureReading::temperature() const
    self.assertAnswer(one.temperature(), 0.0)
    self.assertAnswer(other.temperature(), 0.0)

  def test_set_temperature(self) -> None:
    """What 'setTemperature' answers."""
    one, other = self.one, self.other
    #  void QAmbientTemperatureReading::setTemperature(qreal temperature)
    one.setTemperature(1.5)
    self.assertAnswer(one.temperature(), 1.5)
    other.setTemperature(0.25)
    self.assertAnswer(other.temperature(), 0.25)

  def test_made(self) -> None:
    """What a new QAmbientTemperatureReading answers."""
    #  QAmbientTemperatureReading::QAmbientTemperatureReading(QObject
    #      *parent)
    parent = QObject()
    made = QAmbientTemperatureReading(parent)
    parent2 = QObject()
    made = QAmbientTemperatureReading(parent2)
    made = QAmbientTemperatureReading()

class TestQAmbientTemperatureReadingOfQt(TestQAmbientTemperatureReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
