"""
TestQProximityFilter asks each function of QProximityFilter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QEntity, QNode
from cutienator.Qt3DRender import QProximityFilter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQProximityFilter(CharonTest):
  """The functions of QProximityFilter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProximityFilter()
    self.other = QProximityFilter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QProximityFilter::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QProximityFilter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QProximityFilter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProximityFilter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProximityFilter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QProximityFilter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_entity(self) -> None:
    """What 'entity' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DRender::QProximityFilter::entity() const
    self.assertIsNone(one.entity())
    self.assertIsNone(other.entity())

  def test_distance_threshold(self) -> None:
    """What 'distanceThreshold' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QProximityFilter::distanceThreshold() const
    self.assertAnswer(one.distanceThreshold(), 0.0)
    self.assertAnswer(other.distanceThreshold(), 0.0)

  def test_set_entity(self) -> None:
    """What 'setEntity' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QProximityFilter::setEntity(Qt3DCore::QEntity
    #      *entity)
    entity = QEntity()
    one.setEntity(entity)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    entity2 = QEntity()
    other.setEntity(entity2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_distance_threshold(self) -> None:
    """What 'setDistanceThreshold' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QProximityFilter::setDistanceThreshold(float
    #      distanceThreshold)
    one.setDistanceThreshold(1.5)
    self.assertAnswer(one.distanceThreshold(), 1.5)
    other.setDistanceThreshold(0.25)
    self.assertAnswer(other.distanceThreshold(), 0.25)

  def test_made(self) -> None:
    """What a new QProximityFilter answers."""
    #  Qt3DRender::QProximityFilter::QProximityFilter(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QProximityFilter(parent)
    parent2 = QNode()
    made = QProximityFilter(parent2)
    made = QProximityFilter()

  def test_entity_changed(self) -> None:
    """What 'entityChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QProximityFilter::entityChanged(Qt3DCore::QEntity
    #      *entity)
    entity = QEntity()
    self.assertEmits(one.entityChanged, (entity,), (entity,))
    entity2 = QEntity()
    self.assertEmits(other.entityChanged, (entity2,), (entity2,))

  def test_distance_threshold_changed(self) -> None:
    """What 'distanceThresholdChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QProximityFilter::distanceThresholdChanged(float
    #      distanceThreshold)
    self.assertEmits(one.distanceThresholdChanged, (1.5,), (1.5,))
    self.assertEmits(other.distanceThresholdChanged, (0.25,), (0.25,))
