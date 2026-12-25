"""
TestQTapGesture asks each function of QTapGesture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtWidgets import QApplication, QTapGesture

from tests.charon_test import CharonTest


class TestQTapGesture(CharonTest):
  """The functions of QTapGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTapGesture()
    self.other = QTapGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTapGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTapGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTapGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTapGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTapGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTapGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QTapGesture::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTapGesture::setPosition(const QPointF &pos)
    one.setPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.position(), QPointF(1.5, -2.0))
    other.setPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.position(), QPointF(-0.75, 3.25))

  def test_made(self) -> None:
    """What a new QTapGesture answers."""
    #  QTapGesture::QTapGesture(QObject *parent)
    parent = QObject()
    made = QTapGesture(parent)
    parent2 = QObject()
    made = QTapGesture(parent2)
    made = QTapGesture()
