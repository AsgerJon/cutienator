"""
TestQIRProximityReading asks each function of QIRProximityReading what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QIRProximityReading

from tests.charon_test import CharonTest


class TestQIRProximityReading(CharonTest):
  """The functions of QIRProximityReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIRProximityReading()
    self.other = QIRProximityReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QIRProximityReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QIRProximityReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QIRProximityReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QIRProximityReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QIRProximityReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QIRProximityReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reflectance(self) -> None:
    """What 'reflectance' answers."""
    one, other = self.one, self.other
    #  qreal QIRProximityReading::reflectance() const
    self.assertAnswer(one.reflectance(), 0.0)
    self.assertAnswer(other.reflectance(), 0.0)

  def test_set_reflectance(self) -> None:
    """What 'setReflectance' answers."""
    one, other = self.one, self.other
    #  void QIRProximityReading::setReflectance(qreal reflectance)
    one.setReflectance(1.5)
    self.assertAnswer(one.reflectance(), 1.5)
    other.setReflectance(0.25)
    self.assertAnswer(other.reflectance(), 0.25)

  def test_made(self) -> None:
    """What a new QIRProximityReading answers."""
    #  QIRProximityReading::QIRProximityReading(QObject *parent)
    parent = QObject()
    made = QIRProximityReading(parent)
    parent2 = QObject()
    made = QIRProximityReading(parent2)
    made = QIRProximityReading()

class TestQIRProximityReadingOfQt(TestQIRProximityReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
