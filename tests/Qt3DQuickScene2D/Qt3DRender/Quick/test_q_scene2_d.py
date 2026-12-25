"""
TestQScene2D asks each function of QScene2D what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QEntity, QNode
from cutienator.Qt3DQuickScene2D.Qt3DRender.Quick import QScene2D
from cutienator.Qt3DRender import QRenderTargetOutput
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickItem

from tests.charon_test import CharonTest


class TestQScene2D(CharonTest):
  """The functions of QScene2D."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScene2D()
    self.other = QScene2D()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::Quick::QScene2D::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QScene2D.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QScene2D.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScene2D.tr('Hello World'), 'Hello World')
    self.assertAnswer(QScene2D.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::Quick::QScene2D::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_output(self) -> None:
    """What 'output' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QRenderTargetOutput *Qt3DRender::Quick::QScene2D::output()
    #      const
    self.assertIsNone(one.output())
    self.assertIsNone(other.output())

  def test_render_policy(self) -> None:
    """What 'renderPolicy' answers."""
    one, other = self.one, self.other
    #  QScene2D::RenderPolicy Qt3DRender::Quick::QScene2D::renderPolicy()
    #      const
    self.assertAnswer(one.renderPolicy(), QScene2D.RenderPolicy.Continuous)
    self.assertAnswer(other.renderPolicy(), QScene2D.RenderPolicy.Continuous)

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QQuickItem *Qt3DRender::Quick::QScene2D::item() const
    self.assertIsNone(one.item())
    self.assertIsNone(other.item())

  def test_is_mouse_enabled(self) -> None:
    """What 'isMouseEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::Quick::QScene2D::isMouseEnabled() const
    self.assertAnswer(one.isMouseEnabled(), True)
    self.assertAnswer(other.isMouseEnabled(), True)

  def test_entities(self) -> None:
    """What 'entities' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DCore::QEntity *> Qt3DRender::Quick::QScene2D::entities()
    #      const
    self.assertEqual(len(one.entities()), 0)
    self.assertEqual(len(other.entities()), 0)

  def test_set_output(self) -> None:
    """What 'setOutput' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::Quick::QScene2D::setOutput(Qt3DRender::QRenderTargetOu
    #      tput *output)
    output = QRenderTargetOutput()
    one.setOutput(output)
    output2 = QRenderTargetOutput()
    other.setOutput(output2)

  def test_set_item(self) -> None:
    """What 'setItem' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::setItem(QQuickItem *item)
    item = QQuickItem()
    one.setItem(item)
    item2 = QQuickItem()
    other.setItem(item2)

  def test_set_mouse_enabled(self) -> None:
    """What 'setMouseEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::setMouseEnabled(bool enabled)
    one.setMouseEnabled(True)
    other.setMouseEnabled(False)
    self.assertAnswer(other.isMouseEnabled(), False)

  def test_made(self) -> None:
    """What a new QScene2D answers."""
    #  Qt3DRender::Quick::QScene2D::QScene2D(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QScene2D(parent)
    parent2 = QNode()
    made = QScene2D(parent2)
    made = QScene2D()

  def test_add_entity(self) -> None:
    """What 'addEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::addEntity(Qt3DCore::QEntity *entity)
    entity = QEntity()
    one.addEntity(entity)
    self.assertEqual(len(one.entities()), 1)
    entity2 = QEntity()
    other.addEntity(entity2)
    self.assertEqual(len(other.entities()), 1)

  def test_remove_entity(self) -> None:
    """What 'removeEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::removeEntity(Qt3DCore::QEntity
    #      *entity)
    entity = QEntity()
    one.removeEntity(entity)
    entity2 = QEntity()
    other.removeEntity(entity2)

  def test_output_changed(self) -> None:
    """What 'outputChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::outputChanged(Qt3DRender::QRenderTar
    #      getOutput *output)
    output = QRenderTargetOutput()
    self.assertEmits(one.outputChanged, (output,), (output,))
    output2 = QRenderTargetOutput()
    self.assertEmits(other.outputChanged, (output2,), (output2,))

  def test_item_changed(self) -> None:
    """What 'itemChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::itemChanged(QQuickItem *item)
    item = QQuickItem()
    self.assertEmits(one.itemChanged, (item,), (item,))
    item2 = QQuickItem()
    self.assertEmits(other.itemChanged, (item2,), (item2,))

  def test_mouse_enabled_changed(self) -> None:
    """What 'mouseEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::Quick::QScene2D::mouseEnabledChanged(bool enabled)
    self.assertEmits(one.mouseEnabledChanged, (True,), (True,))
    self.assertEmits(other.mouseEnabledChanged, (False,), (False,))
