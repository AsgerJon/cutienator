"""
TestQAmbientLightReading asks each function of QAmbientLightReading what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QAmbientLightReading

from tests.charon_test import CharonTest


class TestQAmbientLightReading(CharonTest):
  """The functions of QAmbientLightReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAmbientLightReading()
    self.other = QAmbientLightReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAmbientLightReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAmbientLightReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAmbientLightReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAmbientLightReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAmbientLightReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAmbientLightReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_light_level(self) -> None:
    """What 'lightLevel' answers."""
    one, other = self.one, self.other
    #  LightLevel QAmbientLightReading::lightLevel() const
    self.assertAnswer(
        one.lightLevel(), QAmbientLightReading.LightLevel.Undefined)
    self.assertAnswer(
        other.lightLevel(), QAmbientLightReading.LightLevel.Undefined)

  def test_set_light_level(self) -> None:
    """What 'setLightLevel' answers."""
    one, other = self.one, self.other
    #  void QAmbientLightReading::setLightLevel(LightLevel lightLevel)
    one.setLightLevel(QAmbientLightReading.LightLevel.Dark)
    self.assertAnswer(one.lightLevel(), QAmbientLightReading.LightLevel.Dark)
    other.setLightLevel(QAmbientLightReading.LightLevel.Sunny)
    self.assertAnswer(
        other.lightLevel(), QAmbientLightReading.LightLevel.Sunny)

  def test_made(self) -> None:
    """What a new QAmbientLightReading answers."""
    #  QAmbientLightReading::QAmbientLightReading(QObject *parent)
    parent = QObject()
    made = QAmbientLightReading(parent)
    parent2 = QObject()
    made = QAmbientLightReading(parent2)
    made = QAmbientLightReading()

class TestQAmbientLightReadingOfQt(TestQAmbientLightReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
