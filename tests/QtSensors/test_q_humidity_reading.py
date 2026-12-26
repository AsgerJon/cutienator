"""
TestQHumidityReading asks each function of QHumidityReading what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QHumidityReading

from tests.charon_test import CharonTest


class TestQHumidityReading(CharonTest):
  """The functions of QHumidityReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHumidityReading()
    self.other = QHumidityReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHumidityReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHumidityReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHumidityReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHumidityReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHumidityReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHumidityReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_relative_humidity(self) -> None:
    """What 'relativeHumidity' answers."""
    one, other = self.one, self.other
    #  qreal QHumidityReading::relativeHumidity() const
    self.assertAnswer(one.relativeHumidity(), 0.0)
    self.assertAnswer(other.relativeHumidity(), 0.0)

  def test_absolute_humidity(self) -> None:
    """What 'absoluteHumidity' answers."""
    one, other = self.one, self.other
    #  qreal QHumidityReading::absoluteHumidity() const
    self.assertAnswer(one.absoluteHumidity(), 0.0)
    self.assertAnswer(other.absoluteHumidity(), 0.0)

  def test_set_relative_humidity(self) -> None:
    """What 'setRelativeHumidity' answers."""
    one, other = self.one, self.other
    #  void QHumidityReading::setRelativeHumidity(qreal percent)
    one.setRelativeHumidity(1.5)
    self.assertAnswer(one.relativeHumidity(), 1.5)
    other.setRelativeHumidity(0.25)
    self.assertAnswer(other.relativeHumidity(), 0.25)

  def test_set_absolute_humidity(self) -> None:
    """What 'setAbsoluteHumidity' answers."""
    one, other = self.one, self.other
    #  void QHumidityReading::setAbsoluteHumidity(qreal value)
    one.setAbsoluteHumidity(1.5)
    self.assertAnswer(one.absoluteHumidity(), 1.5)
    other.setAbsoluteHumidity(0.25)
    self.assertAnswer(other.absoluteHumidity(), 0.25)

  def test_made(self) -> None:
    """What a new QHumidityReading answers."""
    #  QHumidityReading::QHumidityReading(QObject *parent)
    parent = QObject()
    made = QHumidityReading(parent)
    parent2 = QObject()
    made = QHumidityReading(parent2)
    made = QHumidityReading()

class TestQHumidityReadingOfQt(TestQHumidityReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
