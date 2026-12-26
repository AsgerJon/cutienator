"""
TestQSensorReading asks each function of QSensorReading what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtSensors import QAccelerometerReading, QSensorReading

from tests.charon_test import CharonTest


class TestQSensorReading(CharonTest):
  """The functions of QSensorReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccelerometerReading()
    self.other = QAccelerometerReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSensorReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSensorReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSensorReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSensorReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSensorReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSensorReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  quint64 QSensorReading::timestamp() const
    self.assertAnswer(one.timestamp(), 0)
    self.assertAnswer(other.timestamp(), 0)

  def test_value_count(self) -> None:
    """What 'valueCount' answers."""
    one, other = self.one, self.other
    #  int QSensorReading::valueCount() const
    self.assertAnswer(one.valueCount(), 3)
    self.assertAnswer(other.valueCount(), 3)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QSensorReading::value(int index) const
    self.assertAnswer(one.value(2), QVariant(0.0))
    self.assertAnswer(other.value(3), QVariant())

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QSensorReading::setTimestamp(quint64 timestamp)
    one.setTimestamp(2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestamp(3)
    self.assertAnswer(other.timestamp(), 3)

class TestQSensorReadingOfQt(TestQSensorReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
