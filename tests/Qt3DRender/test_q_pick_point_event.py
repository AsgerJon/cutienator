"""
TestQPickPointEvent asks each function of QPickPointEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QPickPointEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPickPointEvent(CharonTest):
  """The functions of QPickPointEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPickPointEvent()
    self.other = QPickPointEvent()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPickPointEvent::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPickPointEvent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPickPointEvent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPickPointEvent.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPickPointEvent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPickPointEvent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_point_index(self) -> None:
    """What 'pointIndex' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickPointEvent::pointIndex() const
    self.assertAnswer(one.pointIndex(), 0)
    self.assertAnswer(other.pointIndex(), 0)

  def test_made(self) -> None:
    """What a new QPickPointEvent answers."""
    #  Qt3DRender::QPickPointEvent::QPickPointEvent()
    made = QPickPointEvent()
