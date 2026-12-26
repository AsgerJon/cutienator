"""
TestQCompassReading asks each function of QCompassReading what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QCompassReading

from tests.charon_test import CharonTest


class TestQCompassReading(CharonTest):
  """The functions of QCompassReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCompassReading()
    self.other = QCompassReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCompassReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCompassReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCompassReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCompassReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCompassReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCompassReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_azimuth(self) -> None:
    """What 'azimuth' answers."""
    one, other = self.one, self.other
    #  qreal QCompassReading::azimuth() const
    self.assertAnswer(one.azimuth(), 0.0)
    self.assertAnswer(other.azimuth(), 0.0)

  def test_calibration_level(self) -> None:
    """What 'calibrationLevel' answers."""
    one, other = self.one, self.other
    #  qreal QCompassReading::calibrationLevel() const
    self.assertAnswer(one.calibrationLevel(), 0.0)
    self.assertAnswer(other.calibrationLevel(), 0.0)

  def test_set_azimuth(self) -> None:
    """What 'setAzimuth' answers."""
    one, other = self.one, self.other
    #  void QCompassReading::setAzimuth(qreal azimuth)
    one.setAzimuth(1.5)
    self.assertAnswer(one.azimuth(), 1.5)
    other.setAzimuth(0.25)
    self.assertAnswer(other.azimuth(), 0.25)

  def test_set_calibration_level(self) -> None:
    """What 'setCalibrationLevel' answers."""
    one, other = self.one, self.other
    #  void QCompassReading::setCalibrationLevel(qreal calibrationLevel)
    one.setCalibrationLevel(1.5)
    self.assertAnswer(one.calibrationLevel(), 1.5)
    other.setCalibrationLevel(0.25)
    self.assertAnswer(other.calibrationLevel(), 0.25)

  def test_made(self) -> None:
    """What a new QCompassReading answers."""
    #  QCompassReading::QCompassReading(QObject *parent)
    parent = QObject()
    made = QCompassReading(parent)
    parent2 = QObject()
    made = QCompassReading(parent2)
    made = QCompassReading()

class TestQCompassReadingOfQt(TestQCompassReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
