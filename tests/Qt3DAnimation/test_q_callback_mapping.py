"""
TestQCallbackMapping asks each function of QCallbackMapping what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QCallbackMapping
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCallbackMapping(CharonTest):
  """The functions of QCallbackMapping."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCallbackMapping()
    self.other = QCallbackMapping()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QCallbackMapping::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QCallbackMapping.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCallbackMapping.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCallbackMapping.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCallbackMapping.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QCallbackMapping::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_channel_name(self) -> None:
    """What 'channelName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QCallbackMapping::channelName() const
    self.assertAnswer(one.channelName(), '')
    self.assertAnswer(other.channelName(), '')

  def test_callback(self) -> None:
    """What 'callback' answers."""
    one, other = self.one, self.other
    #  QAnimationCallback *Qt3DAnimation::QCallbackMapping::callback() const
    self.assertIsNone(one.callback())
    self.assertIsNone(other.callback())

  def test_set_channel_name(self) -> None:
    """What 'setChannelName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QCallbackMapping::setChannelName(const QString
    #      &channelName)
    one.setChannelName('Hello World')
    self.assertAnswer(one.channelName(), 'Hello World')
    other.setChannelName('abcdefgh')
    self.assertAnswer(other.channelName(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QCallbackMapping answers."""
    #  Qt3DAnimation::QCallbackMapping::QCallbackMapping(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QCallbackMapping(parent)
    parent2 = QNode()
    made = QCallbackMapping(parent2)
    made = QCallbackMapping()

  def test_channel_name_changed(self) -> None:
    """What 'channelNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QCallbackMapping::channelNameChanged(QString
    #      channelName)
    self.assertEmits(
        one.channelNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.channelNameChanged, ('abcdefgh',), ('abcdefgh',))
