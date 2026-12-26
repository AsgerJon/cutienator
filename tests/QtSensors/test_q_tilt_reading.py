"""
TestQTiltReading asks each function of QTiltReading what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QTiltReading

from tests.charon_test import CharonTest


class TestQTiltReading(CharonTest):
  """The functions of QTiltReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTiltReading()
    self.other = QTiltReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTiltReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTiltReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTiltReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTiltReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTiltReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTiltReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_y_rotation(self) -> None:
    """What 'yRotation' answers."""
    one, other = self.one, self.other
    #  qreal QTiltReading::yRotation() const
    self.assertAnswer(one.yRotation(), 0.0)
    self.assertAnswer(other.yRotation(), 0.0)

  def test_x_rotation(self) -> None:
    """What 'xRotation' answers."""
    one, other = self.one, self.other
    #  qreal QTiltReading::xRotation() const
    self.assertAnswer(one.xRotation(), 0.0)
    self.assertAnswer(other.xRotation(), 0.0)

  def test_set_yrotation(self) -> None:
    """What 'setYRotation' answers."""
    one, other = self.one, self.other
    #  void QTiltReading::setYRotation(qreal y)
    one.setYRotation(1.5)
    self.assertAnswer(one.yRotation(), 1.5)
    other.setYRotation(0.25)
    self.assertAnswer(other.yRotation(), 0.25)

  def test_set_xrotation(self) -> None:
    """What 'setXRotation' answers."""
    one, other = self.one, self.other
    #  void QTiltReading::setXRotation(qreal x)
    one.setXRotation(1.5)
    self.assertAnswer(one.xRotation(), 1.5)
    other.setXRotation(0.25)
    self.assertAnswer(other.xRotation(), 0.25)

  def test_made(self) -> None:
    """What a new QTiltReading answers."""
    #  QTiltReading::QTiltReading(QObject *parent)
    parent = QObject()
    made = QTiltReading(parent)
    parent2 = QObject()
    made = QTiltReading(parent2)
    made = QTiltReading()

class TestQTiltReadingOfQt(TestQTiltReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
