"""
TestQTaskInterface asks each function of QTaskInterface what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtTaskTree import QTaskInterface

from tests.charon_test import CharonTest


class TestQTaskInterface(CharonTest):
  """The functions of QTaskInterface."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTaskInterface()
    self.other = QTaskInterface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QtTaskTree::QTaskInterface::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTaskInterface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTaskInterface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTaskInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTaskInterface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QtTaskTree::QTaskInterface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTaskInterface answers."""
    #  QtTaskTree::QTaskInterface::QTaskInterface()
    made = QTaskInterface()
    #  QtTaskTree::QTaskInterface::QTaskInterface(QObject *parent)
    parent3 = QObject()
    made = QTaskInterface(parent3)
    parent4 = QObject()
    made = QTaskInterface(parent4)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QTaskInterface::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
