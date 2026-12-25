"""
TestQTechniqueFilter asks each function of QTechniqueFilter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFilterKey, QParameter, QTechniqueFilter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTechniqueFilter(CharonTest):
  """The functions of QTechniqueFilter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTechniqueFilter()
    self.other = QTechniqueFilter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTechniqueFilter::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTechniqueFilter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTechniqueFilter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTechniqueFilter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTechniqueFilter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTechniqueFilter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_match_all(self) -> None:
    """What 'matchAll' answers."""
    one, other = self.one, self.other
    #  QList<QFilterKey *> Qt3DRender::QTechniqueFilter::matchAll() const
    self.assertEqual(len(one.matchAll()), 0)
    self.assertEqual(len(other.matchAll()), 0)

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QTechniqueFilter::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_made(self) -> None:
    """What a new QTechniqueFilter answers."""
    #  Qt3DRender::QTechniqueFilter::QTechniqueFilter(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QTechniqueFilter(parent)
    parent2 = QNode()
    made = QTechniqueFilter(parent2)
    made = QTechniqueFilter()

  def test_add_match(self) -> None:
    """What 'addMatch' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechniqueFilter::addMatch(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.addMatch(filterKey)
    self.assertEqual(len(one.matchAll()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    filterKey2 = QFilterKey()
    other.addMatch(filterKey2)
    self.assertEqual(len(other.matchAll()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_match(self) -> None:
    """What 'removeMatch' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechniqueFilter::removeMatch(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.removeMatch(filterKey)
    filterKey2 = QFilterKey()
    other.removeMatch(filterKey2)

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTechniqueFilter::addParameter(QParameter *p)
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
    #  void Qt3DRender::QTechniqueFilter::removeParameter(QParameter *p)
    p = QParameter()
    one.removeParameter(p)
    p2 = QParameter()
    other.removeParameter(p2)
