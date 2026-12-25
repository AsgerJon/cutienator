"""
TestQEntity asks each function of QEntity what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QComponent, QEntity, QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQEntity(CharonTest):
  """The functions of QEntity."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEntity()
    self.other = QEntity()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QEntity::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QEntity.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QEntity.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QEntity.tr('Hello World'), 'Hello World')
    self.assertAnswer(QEntity.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QEntity::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_components(self) -> None:
    """What 'components' answers."""
    one, other = self.one, self.other
    #  QComponentVector Qt3DCore::QEntity::components() const
    self.assertEqual(len(one.components()), 0)
    self.assertEqual(len(other.components()), 0)

  def test_parent_entity(self) -> None:
    """What 'parentEntity' answers."""
    one, other = self.one, self.other
    #  QEntity *Qt3DCore::QEntity::parentEntity() const
    self.assertIsNone(one.parentEntity())
    self.assertIsNone(other.parentEntity())

  def test_made(self) -> None:
    """What a new QEntity answers."""
    #  Qt3DCore::QEntity::QEntity(QNode *parent)
    parent = QNode()
    made = QEntity(parent)
    parent2 = QNode()
    made = QEntity(parent2)
    made = QEntity()

  def test_add_component(self) -> None:
    """What 'addComponent' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QEntity::addComponent(QComponent *comp)
    comp = QComponent()
    one.addComponent(comp)
    self.assertEqual(len(one.components()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    comp2 = QComponent()
    other.addComponent(comp2)
    self.assertEqual(len(other.components()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_component(self) -> None:
    """What 'removeComponent' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QEntity::removeComponent(QComponent *comp)
    comp = QComponent()
    one.removeComponent(comp)
    comp2 = QComponent()
    other.removeComponent(comp2)
