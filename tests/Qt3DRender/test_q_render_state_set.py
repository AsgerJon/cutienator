"""
TestQRenderStateSet asks each function of QRenderStateSet what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAlphaCoverage, QRenderStateSet
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderStateSet(CharonTest):
  """The functions of QRenderStateSet."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderStateSet()
    self.other = QRenderStateSet()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderStateSet::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QRenderStateSet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderStateSet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderStateSet.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderStateSet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderStateSet::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_render_states(self) -> None:
    """What 'renderStates' answers."""
    one, other = self.one, self.other
    #  QList<QRenderState *> Qt3DRender::QRenderStateSet::renderStates()
    #      const
    self.assertEqual(len(one.renderStates()), 0)
    self.assertEqual(len(other.renderStates()), 0)

  def test_made(self) -> None:
    """What a new QRenderStateSet answers."""
    #  Qt3DRender::QRenderStateSet::QRenderStateSet(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderStateSet(parent)
    parent2 = QNode()
    made = QRenderStateSet(parent2)
    made = QRenderStateSet()

  def test_add_render_state(self) -> None:
    """What 'addRenderState' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderStateSet::addRenderState(QRenderState *state)
    state = QAlphaCoverage()
    one.addRenderState(state)
    self.assertEqual(len(one.renderStates()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    state2 = QAlphaCoverage()
    other.addRenderState(state2)
    self.assertEqual(len(other.renderStates()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_render_state(self) -> None:
    """What 'removeRenderState' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderStateSet::removeRenderState(QRenderState
    #      *state)
    state = QAlphaCoverage()
    one.removeRenderState(state)
    state2 = QAlphaCoverage()
    other.removeRenderState(state2)
