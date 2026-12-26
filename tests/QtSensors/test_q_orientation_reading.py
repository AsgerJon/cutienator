"""
TestQOrientationReading asks each function of QOrientationReading what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QOrientationReading

from tests.charon_test import CharonTest


class TestQOrientationReading(CharonTest):
  """The functions of QOrientationReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOrientationReading()
    self.other = QOrientationReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOrientationReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOrientationReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QOrientationReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOrientationReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOrientationReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOrientationReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Orientation QOrientationReading::orientation() const
    self.assertAnswer(
        one.orientation(), QOrientationReading.Orientation.Undefined)
    self.assertAnswer(
        other.orientation(), QOrientationReading.Orientation.Undefined)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QOrientationReading::setOrientation(Orientation orientation)
    one.setOrientation(QOrientationReading.Orientation.TopUp)
    self.assertAnswer(
        one.orientation(), QOrientationReading.Orientation.TopUp)
    other.setOrientation(QOrientationReading.Orientation.FaceDown)
    self.assertAnswer(
        other.orientation(), QOrientationReading.Orientation.FaceDown)

  def test_made(self) -> None:
    """What a new QOrientationReading answers."""
    #  QOrientationReading::QOrientationReading(QObject *parent)
    parent = QObject()
    made = QOrientationReading(parent)
    parent2 = QObject()
    made = QOrientationReading(parent2)
    made = QOrientationReading()

class TestQOrientationReadingOfQt(TestQOrientationReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
