"""
TestQChannelMapper asks each function of QChannelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QCallbackMapping, QChannelMapper
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQChannelMapper(CharonTest):
  """The functions of QChannelMapper."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChannelMapper()
    self.other = QChannelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QChannelMapper::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QChannelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QChannelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QChannelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QChannelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QChannelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_mappings(self) -> None:
    """What 'mappings' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractChannelMapping *>
    #      Qt3DAnimation::QChannelMapper::mappings() const
    self.assertEqual(len(one.mappings()), 0)
    self.assertEqual(len(other.mappings()), 0)

  def test_made(self) -> None:
    """What a new QChannelMapper answers."""
    #  Qt3DAnimation::QChannelMapper::QChannelMapper(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QChannelMapper(parent)
    parent2 = QNode()
    made = QChannelMapper(parent2)
    made = QChannelMapper()

  def test_add_mapping(self) -> None:
    """What 'addMapping' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapper::addMapping(QAbstractChannelMapping
    #      *mapping)
    mapping = QCallbackMapping()
    one.addMapping(mapping)
    self.assertEqual(len(one.mappings()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    mapping2 = QCallbackMapping()
    other.addMapping(mapping2)
    self.assertEqual(len(other.mappings()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_mapping(self) -> None:
    """What 'removeMapping' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapper::removeMapping(
    #      QAbstractChannelMapping *mapping)
    mapping = QCallbackMapping()
    one.removeMapping(mapping)
    mapping2 = QCallbackMapping()
    other.removeMapping(mapping2)
