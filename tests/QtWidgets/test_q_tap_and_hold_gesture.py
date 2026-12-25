"""
TestQTapAndHoldGesture asks each function of QTapAndHoldGesture what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtWidgets import QApplication, QTapAndHoldGesture

from tests.charon_test import CharonTest


class TestQTapAndHoldGesture(CharonTest):
  """The functions of QTapAndHoldGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTapAndHoldGesture()
    self.other = QTapAndHoldGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTapAndHoldGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTapAndHoldGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTapAndHoldGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTapAndHoldGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTapAndHoldGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_timeout(self) -> None:
    """What 'timeout' answers."""
    #  int QTapAndHoldGesture::timeout()
    self.assertAnswer(QTapAndHoldGesture.timeout(), 700)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTapAndHoldGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QTapAndHoldGesture::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTapAndHoldGesture::setPosition(const QPointF &pos)
    one.setPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.position(), QPointF(1.5, -2.0))
    other.setPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.position(), QPointF(-0.75, 3.25))

  def test_made(self) -> None:
    """What a new QTapAndHoldGesture answers."""
    #  QTapAndHoldGesture::QTapAndHoldGesture(QObject *parent)
    parent = QObject()
    made = QTapAndHoldGesture(parent)
    parent2 = QObject()
    made = QTapAndHoldGesture(parent2)
    made = QTapAndHoldGesture()
