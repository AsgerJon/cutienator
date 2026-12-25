"""
TestQTechnique asks each function of QTechnique what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFilterKey, QGraphicsApiFilter, QParameter
from cutienator.Qt3DRender import QRenderPass, QTechnique
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTechnique(CharonTest):
  """The functions of QTechnique."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTechnique()
    self.other = QTechnique()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTechnique::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QTechnique.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTechnique.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTechnique.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTechnique.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTechnique::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_filter_keys(self) -> None:
    """What 'filterKeys' answers."""
    one, other = self.one, self.other
    #  QList<QFilterKey *> Qt3DRender::QTechnique::filterKeys() const
    self.assertEqual(len(one.filterKeys()), 0)
    self.assertEqual(len(other.filterKeys()), 0)

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QTechnique::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_render_passes(self) -> None:
    """What 'renderPasses' answers."""
    one, other = self.one, self.other
    #  QList<QRenderPass *> Qt3DRender::QTechnique::renderPasses() const
    self.assertEqual(len(one.renderPasses()), 0)
    self.assertEqual(len(other.renderPasses()), 0)

  def test_made(self) -> None:
    """What a new QTechnique answers."""
    #  Qt3DRender::QTechnique::QTechnique(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTechnique(parent)
    parent2 = QNode()
    made = QTechnique(parent2)
    made = QTechnique()

  def test_add_filter_key(self) -> None:
    """What 'addFilterKey' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::addFilterKey(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.addFilterKey(filterKey)
    self.assertEqual(len(one.filterKeys()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    filterKey2 = QFilterKey()
    other.addFilterKey(filterKey2)
    self.assertEqual(len(other.filterKeys()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_filter_key(self) -> None:
    """What 'removeFilterKey' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::removeFilterKey(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.removeFilterKey(filterKey)
    filterKey2 = QFilterKey()
    other.removeFilterKey(filterKey2)

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::addParameter(QParameter *p)
    p = QParameter()
    one.addParameter(p)
    self.assertEqual(len(one.parameters()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    p2 = QParameter()
    other.addParameter(p2)
    self.assertEqual(len(other.parameters()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_parameter(self) -> None:
    """What 'removeParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::removeParameter(QParameter *p)
    p = QParameter()
    one.removeParameter(p)
    p2 = QParameter()
    other.removeParameter(p2)

  def test_add_render_pass(self) -> None:
    """What 'addRenderPass' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::addRenderPass(QRenderPass *pass)
    handed = QRenderPass()
    one.addRenderPass(handed)
    self.assertEqual(len(one.renderPasses()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    handed2 = QRenderPass()
    other.addRenderPass(handed2)
    self.assertEqual(len(other.renderPasses()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_render_pass(self) -> None:
    """What 'removeRenderPass' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechnique::removeRenderPass(QRenderPass *pass)
    handed = QRenderPass()
    one.removeRenderPass(handed)
    handed2 = QRenderPass()
    other.removeRenderPass(handed2)

  def test_graphics_api_filter(self) -> None:
    """What 'graphicsApiFilter' answers."""
    one, other = self.one, self.other
    #  QGraphicsApiFilter *Qt3DRender::QTechnique::graphicsApiFilter()
    self.assertIs(type(one.graphicsApiFilter()), QGraphicsApiFilter)
    self.assertIs(type(other.graphicsApiFilter()), QGraphicsApiFilter)
