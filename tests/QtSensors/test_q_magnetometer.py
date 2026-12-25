"""
TestQMagnetometer asks each function of QMagnetometer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QMagnetometer

from tests.charon_test import CharonTest


class TestQMagnetometer(CharonTest):
  """The functions of QMagnetometer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMagnetometer()
    self.other = QMagnetometer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMagnetometer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMagnetometer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMagnetometer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMagnetometer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMagnetometer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMagnetometer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QMagnetometerReading *QMagnetometer::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_return_geo_values(self) -> None:
    """What 'returnGeoValues' answers."""
    one, other = self.one, self.other
    #  bool QMagnetometer::returnGeoValues() const
    self.assertAnswer(one.returnGeoValues(), True)
    self.assertAnswer(other.returnGeoValues(), True)

  def test_set_return_geo_values(self) -> None:
    """What 'setReturnGeoValues' answers."""
    one, other = self.one, self.other
    #  void QMagnetometer::setReturnGeoValues(bool returnGeoValues)
    one.setReturnGeoValues(True)
    other.setReturnGeoValues(False)
    self.assertAnswer(other.returnGeoValues(), False)

  def test_made(self) -> None:
    """What a new QMagnetometer answers."""
    #  QMagnetometer::QMagnetometer(QObject *parent)
    parent = QObject()
    made = QMagnetometer(parent)
    parent2 = QObject()
    made = QMagnetometer(parent2)
    made = QMagnetometer()

  def test_return_geo_values_changed(self) -> None:
    """What 'returnGeoValuesChanged' answers."""
    one, other = self.one, self.other
    #  void QMagnetometer::returnGeoValuesChanged(bool returnGeoValues)
    self.assertEmits(one.returnGeoValuesChanged, (True,), (True,))
    self.assertEmits(other.returnGeoValuesChanged, (False,), (False,))
