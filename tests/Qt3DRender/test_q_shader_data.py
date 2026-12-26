"""
TestQShaderData asks each function of QShaderData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QShaderData
from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQShaderData(CharonTest):
  """The functions of QShaderData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderData()
    self.other = QShaderData()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QShaderData::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QShaderData.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QShaderData.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShaderData.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QShaderData.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QShaderData::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QShaderData answers."""
    #  Qt3DRender::QShaderData::QShaderData(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QShaderData(parent)
    parent2 = QNode()
    made = QShaderData(parent2)
    made = QShaderData()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QShaderData::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQShaderDataOfQt(TestQShaderData):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
