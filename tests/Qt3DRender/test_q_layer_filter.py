"""
TestQLayerFilter asks each function of QLayerFilter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QLayerFilter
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
