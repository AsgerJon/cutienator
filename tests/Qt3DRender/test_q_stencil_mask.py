"""
TestQStencilMask asks each function of QStencilMask what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QStencilMask
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQStencilMask(CharonTest):
  """The functions of QStencilMask."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStencilMask()
    self.other = QStencilMask()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QStencilMask::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QStencilMask.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QStencilMask.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStencilMask.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStencilMask.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QStencilMask::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_front_output_mask(self) -> None:
    """What 'frontOutputMask' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QStencilMask::frontOutputMask() const
    self.assertAnswer(one.frontOutputMask(), 0)
    self.assertAnswer(other.frontOutputMask(), 0)

  def test_back_output_mask(self) -> None:
    """What 'backOutputMask' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QStencilMask::backOutputMask() const
    self.assertAnswer(one.backOutputMask(), 0)
    self.assertAnswer(other.backOutputMask(), 0)

  def test_set_front_output_mask(self) -> None:
    """What 'setFrontOutputMask' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilMask::setFrontOutputMask(uint
    #      frontOutputMask)
    one.setFrontOutputMask(2)
    self.assertAnswer(one.frontOutputMask(), 2)
    other.setFrontOutputMask(3)
    self.assertAnswer(other.frontOutputMask(), 3)

  def test_set_back_output_mask(self) -> None:
    """What 'setBackOutputMask' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilMask::setBackOutputMask(uint backOutputMask)
    one.setBackOutputMask(2)
    self.assertAnswer(one.backOutputMask(), 2)
    other.setBackOutputMask(3)
    self.assertAnswer(other.backOutputMask(), 3)

  def test_made(self) -> None:
    """What a new QStencilMask answers."""
    #  Qt3DRender::QStencilMask::QStencilMask(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QStencilMask(parent)
    parent2 = QNode()
    made = QStencilMask(parent2)
    made = QStencilMask()

  def test_front_output_mask_changed(self) -> None:
    """What 'frontOutputMaskChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilMask::frontOutputMaskChanged(uint
    #      frontOutputMask)
    self.assertEmits(one.frontOutputMaskChanged, (2,), (2,))
    self.assertEmits(other.frontOutputMaskChanged, (3,), (3,))

  def test_back_output_mask_changed(self) -> None:
    """What 'backOutputMaskChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilMask::backOutputMaskChanged(uint
    #      backOutputMask)
    self.assertEmits(one.backOutputMaskChanged, (2,), (2,))
    self.assertEmits(other.backOutputMaskChanged, (3,), (3,))
