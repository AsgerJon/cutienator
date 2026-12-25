"""
TestQRenderTargetSelector asks each function of QRenderTargetSelector what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRenderTarget, QRenderTargetSelector
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderTargetSelector(CharonTest):
  """The functions of QRenderTargetSelector."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderTargetSelector()
    self.other = QRenderTargetSelector()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderTargetSelector::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QRenderTargetSelector.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QRenderTargetSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderTargetSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderTargetSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderTargetSelector::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QRenderTarget *Qt3DRender::QRenderTargetSelector::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_set_target(self) -> None:
    """What 'setTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetSelector::setTarget(QRenderTarget
    #      *target)
    target = QRenderTarget()
    one.setTarget(target)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    target2 = QRenderTarget()
    other.setTarget(target2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QRenderTargetSelector answers."""
    #  Qt3DRender::QRenderTargetSelector::QRenderTargetSelector(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderTargetSelector(parent)
    parent2 = QNode()
    made = QRenderTargetSelector(parent2)
    made = QRenderTargetSelector()

  def test_target_changed(self) -> None:
    """What 'targetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetSelector::targetChanged(QRenderTarget
    #      *target)
    target = QRenderTarget()
    self.assertEmits(one.targetChanged, (target,), (target,))
    target2 = QRenderTarget()
    self.assertEmits(other.targetChanged, (target2,), (target2,))
