"""
TestQRenderTarget asks each function of QRenderTarget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRenderTarget, QRenderTargetOutput
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderTarget(CharonTest):
  """The functions of QRenderTarget."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderTarget()
    self.other = QRenderTarget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderTarget::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QRenderTarget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderTarget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderTarget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderTarget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderTarget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_outputs(self) -> None:
    """What 'outputs' answers."""
    one, other = self.one, self.other
    #  QList<QRenderTargetOutput *> Qt3DRender::QRenderTarget::outputs()
    #      const
    self.assertEqual(len(one.outputs()), 0)
    self.assertEqual(len(other.outputs()), 0)

  def test_made(self) -> None:
    """What a new QRenderTarget answers."""
    #  Qt3DRender::QRenderTarget::QRenderTarget(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderTarget(parent)
    parent2 = QNode()
    made = QRenderTarget(parent2)
    made = QRenderTarget()

  def test_add_output(self) -> None:
    """What 'addOutput' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTarget::addOutput(QRenderTargetOutput *output)
    output = QRenderTargetOutput()
    one.addOutput(output)
    self.assertEqual(len(one.outputs()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    output2 = QRenderTargetOutput()
    other.addOutput(output2)
    self.assertEqual(len(other.outputs()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_output(self) -> None:
    """What 'removeOutput' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTarget::removeOutput(QRenderTargetOutput
    #      *output)
    output = QRenderTargetOutput()
    one.removeOutput(output)
    output2 = QRenderTargetOutput()
    other.removeOutput(output2)
