"""
TestQQuickAttachedPropertyPropagator asks each function of
QQuickAttachedPropertyPropagator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuickControls2 import QQuickAttachedPropertyPropagator

from tests.charon_test import CharonTest


class TestQQuickAttachedPropertyPropagator(CharonTest):
  """The functions of QQuickAttachedPropertyPropagator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickAttachedPropertyPropagator()
    self.other = QQuickAttachedPropertyPropagator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuickAttachedPropertyPropagator::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QQuickAttachedPropertyPropagator.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QQuickAttachedPropertyPropagator.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QQuickAttachedPropertyPropagator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuickAttachedPropertyPropagator.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuickAttachedPropertyPropagator::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_attached_children(self) -> None:
    """What 'attachedChildren' answers."""
    one, other = self.one, self.other
    #  QList<QQuickAttachedPropertyPropagator *>
    #      QQuickAttachedPropertyPropagator::attachedChildren() const
    self.assertEqual(len(one.attachedChildren()), 0)
    self.assertEqual(len(other.attachedChildren()), 0)

  def test_attached_parent(self) -> None:
    """What 'attachedParent' answers."""
    one, other = self.one, self.other
    #  QQuickAttachedPropertyPropagator
    #      *QQuickAttachedPropertyPropagator::attachedParent() const
    self.assertIsNone(one.attachedParent())
    self.assertIsNone(other.attachedParent())

  def test_made(self) -> None:
    """What a new QQuickAttachedPropertyPropagator answers."""
    #  QQuickAttachedPropertyPropagator::QQuickAttachedPropertyPropagator(QOb
    #      ject *parent)
    parent = QObject()
    made = QQuickAttachedPropertyPropagator(parent)
    parent2 = QObject()
    made = QQuickAttachedPropertyPropagator(parent2)
    made = QQuickAttachedPropertyPropagator()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QQuickAttachedPropertyPropagator::initialize()
    one.initialize()
    other.initialize()

  def test_attached_parent_change(self) -> None:
    """What 'attachedParentChange' answers."""
    one, other = self.one, self.other
    #  void QQuickAttachedPropertyPropagator::attachedParentChange(
    #      QQuickAttachedPropertyPropagator *newParent,
    #      QQuickAttachedPropertyPropagator *oldParent)
    newParent = QQuickAttachedPropertyPropagator()
    oldParent = QQuickAttachedPropertyPropagator()
    one.attachedParentChange(newParent, oldParent)
    newParent2 = QQuickAttachedPropertyPropagator()
    oldParent2 = QQuickAttachedPropertyPropagator()
    other.attachedParentChange(newParent2, oldParent2)

class TestQQuickAttachedPropertyPropagatorOfQt(
    TestQQuickAttachedPropertyPropagator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
