"""
TestQPanGesture asks each function of QPanGesture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtWidgets import QApplication, QPanGesture

from tests.charon_test import CharonTest


class TestQPanGesture(CharonTest):
  """The functions of QPanGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPanGesture()
    self.other = QPanGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPanGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPanGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPanGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPanGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPanGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPanGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_last_offset(self) -> None:
    """What 'lastOffset' answers."""
    one, other = self.one, self.other
    #  QPointF QPanGesture::lastOffset() const
    self.assertAnswer(one.lastOffset(), QPointF(0.0, 0.0))
    self.assertAnswer(other.lastOffset(), QPointF(0.0, 0.0))

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  QPointF QPanGesture::offset() const
    self.assertAnswer(one.offset(), QPointF(0.0, 0.0))
    self.assertAnswer(other.offset(), QPointF(0.0, 0.0))

  def test_delta(self) -> None:
    """What 'delta' answers."""
    one, other = self.one, self.other
    #  QPointF QPanGesture::delta() const
    self.assertAnswer(one.delta(), QPointF(0.0, 0.0))
    self.assertAnswer(other.delta(), QPointF(0.0, 0.0))

  def test_acceleration(self) -> None:
    """What 'acceleration' answers."""
    one, other = self.one, self.other
    #  qreal QPanGesture::acceleration() const
    self.assertAnswer(one.acceleration(), 0.0)
    self.assertAnswer(other.acceleration(), 0.0)

  def test_set_last_offset(self) -> None:
    """What 'setLastOffset' answers."""
    one, other = self.one, self.other
    #  void QPanGesture::setLastOffset(const QPointF &value)
    one.setLastOffset(QPointF(1.5, -2.0))
    self.assertAnswer(one.lastOffset(), QPointF(1.5, -2.0))
    self.assertAnswer(one.delta(), QPointF(-1.5, 2.0))
    other.setLastOffset(QPointF(-0.75, 3.25))
    self.assertAnswer(other.lastOffset(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.delta(), QPointF(0.75, -3.25))

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QPanGesture::setOffset(const QPointF &value)
    one.setOffset(QPointF(1.5, -2.0))
    self.assertAnswer(one.offset(), QPointF(1.5, -2.0))
    self.assertAnswer(one.delta(), QPointF(1.5, -2.0))
    other.setOffset(QPointF(-0.75, 3.25))
    self.assertAnswer(other.offset(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.delta(), QPointF(-0.75, 3.25))

  def test_set_acceleration(self) -> None:
    """What 'setAcceleration' answers."""
    one, other = self.one, self.other
    #  void QPanGesture::setAcceleration(qreal value)
    one.setAcceleration(1.5)
    self.assertAnswer(one.acceleration(), 1.5)
    other.setAcceleration(0.25)
    self.assertAnswer(other.acceleration(), 0.25)

  def test_made(self) -> None:
    """What a new QPanGesture answers."""
    #  QPanGesture::QPanGesture(QObject *parent)
    parent = QObject()
    made = QPanGesture(parent)
    parent2 = QObject()
    made = QPanGesture(parent2)
    made = QPanGesture()
