"""
TestQOrientationSensor asks each function of QOrientationSensor what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QOrientationSensor

from tests.charon_test import CharonTest


class TestQOrientationSensor(CharonTest):
  """The functions of QOrientationSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOrientationSensor()
    self.other = QOrientationSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOrientationSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOrientationSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QOrientationSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOrientationSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOrientationSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOrientationSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QOrientationReading *QOrientationSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QOrientationSensor answers."""
    #  QOrientationSensor::QOrientationSensor(QObject *parent)
    parent = QObject()
    made = QOrientationSensor(parent)
    parent2 = QObject()
    made = QOrientationSensor(parent2)
    made = QOrientationSensor()
