"""
TestQLayerFilter asks each function of QLayerFilter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QLayer, QLayerFilter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLayerFilter(CharonTest):
  """The functions of QLayerFilter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLayerFilter()
    self.other = QLayerFilter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QLayerFilter::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QLayerFilter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLayerFilter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLayerFilter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLayerFilter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QLayerFilter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_layers(self) -> None:
    """What 'layers' answers."""
    one, other = self.one, self.other
    #  QList<QLayer *> Qt3DRender::QLayerFilter::layers() const
    self.assertEqual(len(one.layers()), 0)
    self.assertEqual(len(other.layers()), 0)

  def test_filter_mode(self) -> None:
    """What 'filterMode' answers."""
    one, other = self.one, self.other
    #  FilterMode Qt3DRender::QLayerFilter::filterMode() const
    self.assertAnswer(
        one.filterMode(), QLayerFilter.FilterMode.AcceptAnyMatchingLayers)
    self.assertAnswer(
        other.filterMode(), QLayerFilter.FilterMode.AcceptAnyMatchingLayers)

  def test_set_filter_mode(self) -> None:
    """What 'setFilterMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayerFilter::setFilterMode(FilterMode filterMode)
    one.setFilterMode(QLayerFilter.FilterMode.AcceptAllMatchingLayers)
    self.assertAnswer(
        one.filterMode(), QLayerFilter.FilterMode.AcceptAllMatchingLayers)
    other.setFilterMode(QLayerFilter.FilterMode.DiscardAllMatchingLayers)
    self.assertAnswer(
        other.filterMode(), QLayerFilter.FilterMode.DiscardAllMatchingLayers)

  def test_made(self) -> None:
    """What a new QLayerFilter answers."""
    #  Qt3DRender::QLayerFilter::QLayerFilter(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLayerFilter(parent)
    parent2 = QNode()
    made = QLayerFilter(parent2)
    made = QLayerFilter()

  def test_add_layer(self) -> None:
    """What 'addLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayerFilter::addLayer(QLayer *layer)
    layer = QLayer()
    one.addLayer(layer)
    self.assertEqual(len(one.layers()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    layer2 = QLayer()
    other.addLayer(layer2)
    self.assertEqual(len(other.layers()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_layer(self) -> None:
    """What 'removeLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayerFilter::removeLayer(QLayer *layer)
    layer = QLayer()
    one.removeLayer(layer)
    layer2 = QLayer()
    other.removeLayer(layer2)

  def test_filter_mode_changed(self) -> None:
    """What 'filterModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayerFilter::filterModeChanged(FilterMode
    #      filterMode)
    self.assertEmits(
        one.filterModeChanged,
        (QLayerFilter.FilterMode.AcceptAllMatchingLayers,),
        (QLayerFilter.FilterMode.AcceptAllMatchingLayers,))
    self.assertEmits(
        other.filterModeChanged,
        (QLayerFilter.FilterMode.DiscardAllMatchingLayers,),
        (QLayerFilter.FilterMode.DiscardAllMatchingLayers,))
