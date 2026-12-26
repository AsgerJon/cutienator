"""
TestQRotationReading asks each function of QRotationReading what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QRotationReading

from tests.charon_test import CharonTest


class TestQRotationReading(CharonTest):
  """The functions of QRotationReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRotationReading()
    self.other = QRotationReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRotationReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QRotationReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRotationReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRotationReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRotationReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRotationReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  qreal QRotationReading::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  qreal QRotationReading::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  qreal QRotationReading::z() const
    self.assertAnswer(one.z(), 0.0)
    self.assertAnswer(other.z(), 0.0)

  def test_set_from_euler(self) -> None:
    """What 'setFromEuler' answers."""
    one, other = self.one, self.other
    #  void QRotationReading::setFromEuler(qreal x, qreal y, qreal z)
    one.setFromEuler(1.5, 0.25, 3.0)
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), 0.25)
    self.assertAnswer(one.z(), 3.0)
    other.setFromEuler(0.25, 3.0, -2.5)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.z(), -2.5)

  def test_made(self) -> None:
    """What a new QRotationReading answers."""
    #  QRotationReading::QRotationReading(QObject *parent)
    parent = QObject()
    made = QRotationReading(parent)
    parent2 = QObject()
    made = QRotationReading(parent2)
    made = QRotationReading()

class TestQRotationReadingOfQt(TestQRotationReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
