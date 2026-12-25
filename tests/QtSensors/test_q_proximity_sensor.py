"""
TestQProximitySensor asks each function of QProximitySensor what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QProximitySensor

from tests.charon_test import CharonTest


class TestQProximitySensor(CharonTest):
  """The functions of QProximitySensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProximitySensor()
    self.other = QProximitySensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProximitySensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProximitySensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QProximitySensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProximitySensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProximitySensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProximitySensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QProximityReading *QProximitySensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QProximitySensor answers."""
    #  QProximitySensor::QProximitySensor(QObject *parent)
    parent = QObject()
    made = QProximitySensor(parent)
    parent2 = QObject()
    made = QProximitySensor(parent2)
    made = QProximitySensor()
