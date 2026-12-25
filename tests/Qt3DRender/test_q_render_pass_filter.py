"""
TestQRenderPassFilter asks each function of QRenderPassFilter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFilterKey, QParameter, QRenderPassFilter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderPassFilter(CharonTest):
  """The functions of QRenderPassFilter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderPassFilter()
    self.other = QRenderPassFilter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderPassFilter::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QRenderPassFilter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderPassFilter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderPassFilter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderPassFilter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderPassFilter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_match_any(self) -> None:
    """What 'matchAny' answers."""
    one, other = self.one, self.other
    #  QList<QFilterKey *> Qt3DRender::QRenderPassFilter::matchAny() const
    self.assertEqual(len(one.matchAny()), 0)
    self.assertEqual(len(other.matchAny()), 0)

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QRenderPassFilter::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_made(self) -> None:
    """What a new QRenderPassFilter answers."""
    #  Qt3DRender::QRenderPassFilter::QRenderPassFilter(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QRenderPassFilter(parent)
    parent2 = QNode()
    made = QRenderPassFilter(parent2)
    made = QRenderPassFilter()

  def test_add_match(self) -> None:
    """What 'addMatch' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPassFilter::addMatch(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.addMatch(filterKey)
    self.assertEqual(len(one.matchAny()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    filterKey2 = QFilterKey()
    other.addMatch(filterKey2)
    self.assertEqual(len(other.matchAny()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_match(self) -> None:
    """What 'removeMatch' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPassFilter::removeMatch(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.removeMatch(filterKey)
    filterKey2 = QFilterKey()
    other.removeMatch(filterKey2)

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPassFilter::addParameter(QParameter
    #      *parameter)
    parameter = QParameter()
    one.addParameter(parameter)
    self.assertEqual(len(one.parameters()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    parameter2 = QParameter()
    other.addParameter(parameter2)
    self.assertEqual(len(other.parameters()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_parameter(self) -> None:
    """What 'removeParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPassFilter::removeParameter(QParameter
    #      *parameter)
    parameter = QParameter()
    one.removeParameter(parameter)
    parameter2 = QParameter()
    other.removeParameter(parameter2)
