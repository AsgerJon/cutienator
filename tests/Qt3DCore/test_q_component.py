"""
TestQComponent asks each function of QComponent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QComponent, QEntity, QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQComponent(CharonTest):
  """The functions of QComponent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QComponent()
    self.other = QComponent()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QComponent::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QComponent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QComponent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QComponent.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QComponent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QComponent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_shareable(self) -> None:
    """What 'isShareable' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QComponent::isShareable() const
    self.assertAnswer(one.isShareable(), True)
    self.assertAnswer(other.isShareable(), True)

  def test_entities(self) -> None:
    """What 'entities' answers."""
    one, other = self.one, self.other
    #  QList<QEntity *> Qt3DCore::QComponent::entities() const
    self.assertEqual(len(one.entities()), 0)
    self.assertEqual(len(other.entities()), 0)

  def test_set_shareable(self) -> None:
    """What 'setShareable' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QComponent::setShareable(bool isShareable)
    one.setShareable(True)
    other.setShareable(False)
    self.assertAnswer(other.isShareable(), False)

  def test_made(self) -> None:
    """What a new QComponent answers."""
    #  Qt3DCore::QComponent::QComponent(QNode *parent)
    parent = QNode()
    made = QComponent(parent)
    parent2 = QNode()
    made = QComponent(parent2)
    made = QComponent()

  def test_shareable_changed(self) -> None:
    """What 'shareableChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QComponent::shareableChanged(bool isShareable)
    self.assertEmits(one.shareableChanged, (True,), (True,))
    self.assertEmits(other.shareableChanged, (False,), (False,))

  def test_added_to_entity(self) -> None:
    """What 'addedToEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QComponent::addedToEntity(QEntity *entity)
    entity = QEntity()
    self.assertEmits(one.addedToEntity, (entity,), (entity,))
    entity2 = QEntity()
    self.assertEmits(other.addedToEntity, (entity2,), (entity2,))

  def test_removed_from_entity(self) -> None:
    """What 'removedFromEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QComponent::removedFromEntity(QEntity *entity)
    entity = QEntity()
    self.assertEmits(one.removedFromEntity, (entity,), (entity,))
    entity2 = QEntity()
    self.assertEmits(other.removedFromEntity, (entity2,), (entity2,))
