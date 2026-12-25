"""
TestQPressureSensor asks each function of QPressureSensor what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QPressureSensor

from tests.charon_test import CharonTest


class TestQPressureSensor(CharonTest):
  """The functions of QPressureSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPressureSensor()
    self.other = QPressureSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPressureSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPressureSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPressureSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPressureSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPressureSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPressureSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QPressureReading *QPressureSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QPressureSensor answers."""
    #  QPressureSensor::QPressureSensor(QObject *parent)
    parent = QObject()
    made = QPressureSensor(parent)
    parent2 = QObject()
    made = QPressureSensor(parent2)
    made = QPressureSensor()
