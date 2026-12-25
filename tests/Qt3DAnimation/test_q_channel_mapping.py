"""
TestQChannelMapping asks each function of QChannelMapping what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QChannelMapping
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQChannelMapping(CharonTest):
  """The functions of QChannelMapping."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChannelMapping()
    self.other = QChannelMapping()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QChannelMapping::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QChannelMapping.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QChannelMapping.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QChannelMapping.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QChannelMapping.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QChannelMapping::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_channel_name(self) -> None:
    """What 'channelName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QChannelMapping::channelName() const
    self.assertAnswer(one.channelName(), '')
    self.assertAnswer(other.channelName(), '')

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QNode *Qt3DAnimation::QChannelMapping::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QChannelMapping::property() const
    self.assertAnswer(one.property(), '')
    self.assertAnswer(other.property(), '')

  def test_set_channel_name(self) -> None:
    """What 'setChannelName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::setChannelName(const QString
    #      &channelName)
    one.setChannelName('Hello World')
    self.assertAnswer(one.channelName(), 'Hello World')
    other.setChannelName('abcdefgh')
    self.assertAnswer(other.channelName(), 'abcdefgh')

  def test_set_target(self) -> None:
    """What 'setTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::setTarget(Qt3DCore::QNode
    #      *target)
    target = QNode()
    one.setTarget(target)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    target2 = QNode()
    other.setTarget(target2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_property(self) -> None:
    """What 'setProperty' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::setProperty(const QString
    #      &property)
    one.setProperty('Hello World')
    self.assertAnswer(one.property(), 'Hello World')
    other.setProperty('abcdefgh')
    self.assertAnswer(other.property(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QChannelMapping answers."""
    #  Qt3DAnimation::QChannelMapping::QChannelMapping(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QChannelMapping(parent)
    parent2 = QNode()
    made = QChannelMapping(parent2)
    made = QChannelMapping()

  def test_channel_name_changed(self) -> None:
    """What 'channelNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::channelNameChanged(QString
    #      channelName)
    self.assertEmits(
        one.channelNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.channelNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_target_changed(self) -> None:
    """What 'targetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::targetChanged(Qt3DCore::QNode
    #      *target)
    target = QNode()
    self.assertEmits(one.targetChanged, (target,), (target,))
    target2 = QNode()
    self.assertEmits(other.targetChanged, (target2,), (target2,))

  def test_property_changed(self) -> None:
    """What 'propertyChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelMapping::propertyChanged(QString property)
    self.assertEmits(one.propertyChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.propertyChanged, ('abcdefgh',), ('abcdefgh',))
