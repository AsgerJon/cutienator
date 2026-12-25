"""
TestQPickLineEvent asks each function of QPickLineEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QPickLineEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPickLineEvent(CharonTest):
  """The functions of QPickLineEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPickLineEvent()
    self.other = QPickLineEvent()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPickLineEvent::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPickLineEvent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPickLineEvent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPickLineEvent.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPickLineEvent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPickLineEvent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_edge_index(self) -> None:
    """What 'edgeIndex' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickLineEvent::edgeIndex() const
    self.assertAnswer(one.edgeIndex(), 0)
    self.assertAnswer(other.edgeIndex(), 0)

  def test_vertex1_index(self) -> None:
    """What 'vertex1Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickLineEvent::vertex1Index() const
    self.assertAnswer(one.vertex1Index(), 0)
    self.assertAnswer(other.vertex1Index(), 0)

  def test_vertex2_index(self) -> None:
    """What 'vertex2Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickLineEvent::vertex2Index() const
    self.assertAnswer(one.vertex2Index(), 0)
    self.assertAnswer(other.vertex2Index(), 0)

  def test_made(self) -> None:
    """What a new QPickLineEvent answers."""
    #  Qt3DRender::QPickLineEvent::QPickLineEvent()
    made = QPickLineEvent()
