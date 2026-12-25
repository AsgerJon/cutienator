"""
TestQLightSensor asks each function of QLightSensor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QLightSensor

from tests.charon_test import CharonTest


class TestQLightSensor(CharonTest):
  """The functions of QLightSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLightSensor()
    self.other = QLightSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLightSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLightSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLightSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLightSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLightSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLightSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QLightReading *QLightSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_field_of_view(self) -> None:
    """What 'fieldOfView' answers."""
    one, other = self.one, self.other
    #  qreal QLightSensor::fieldOfView() const
    self.assertAnswer(one.fieldOfView(), 0.0)
    self.assertAnswer(other.fieldOfView(), 0.0)

  def test_set_field_of_view(self) -> None:
    """What 'setFieldOfView' answers."""
    one, other = self.one, self.other
    #  void QLightSensor::setFieldOfView(qreal fieldOfView)
    one.setFieldOfView(1.5)
    self.assertAnswer(one.fieldOfView(), 1.5)
    other.setFieldOfView(0.25)
    self.assertAnswer(other.fieldOfView(), 0.25)

  def test_made(self) -> None:
    """What a new QLightSensor answers."""
    #  QLightSensor::QLightSensor(QObject *parent)
    parent = QObject()
    made = QLightSensor(parent)
    parent2 = QObject()
    made = QLightSensor(parent2)
    made = QLightSensor()

  def test_field_of_view_changed(self) -> None:
    """What 'fieldOfViewChanged' answers."""
    one, other = self.one, self.other
    #  void QLightSensor::fieldOfViewChanged(qreal fieldOfView)
    self.assertEmits(one.fieldOfViewChanged, (1.5,), (1.5,))
    self.assertEmits(other.fieldOfViewChanged, (0.25,), (0.25,))
