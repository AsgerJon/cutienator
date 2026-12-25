"""
TestQRotationSensor asks each function of QRotationSensor what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QRotationSensor

from tests.charon_test import CharonTest


class TestQRotationSensor(CharonTest):
  """The functions of QRotationSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRotationSensor()
    self.other = QRotationSensor()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRotationSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QRotationSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRotationSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRotationSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRotationSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRotationSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QRotationReading *QRotationSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_has_z(self) -> None:
    """What 'hasZ' answers."""
    one, other = self.one, self.other
    #  bool QRotationSensor::hasZ() const
    self.assertAnswer(one.hasZ(), True)
    self.assertAnswer(other.hasZ(), True)

  def test_set_has_z(self) -> None:
    """What 'setHasZ' answers."""
    one, other = self.one, self.other
    #  void QRotationSensor::setHasZ(bool hasZ)
    one.setHasZ(True)
    other.setHasZ(False)
    self.assertAnswer(other.hasZ(), False)

  def test_made(self) -> None:
    """What a new QRotationSensor answers."""
    #  QRotationSensor::QRotationSensor(QObject *parent)
    parent = QObject()
    made = QRotationSensor(parent)
    parent2 = QObject()
    made = QRotationSensor(parent2)
    made = QRotationSensor()

  def test_has_zchanged(self) -> None:
    """What 'hasZChanged' answers."""
    one, other = self.one, self.other
    #  void QRotationSensor::hasZChanged(bool hasZ)
    self.assertEmits(one.hasZChanged, (True,), (True,))
    self.assertEmits(other.hasZChanged, (False,), (False,))
