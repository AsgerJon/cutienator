"""
TestQAbstractChannelMapping asks each function of QAbstractChannelMapping
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractChannelMapping
from cutienator.Qt3DAnimation import QCallbackMapping
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractChannelMapping(CharonTest):
  """The functions of QAbstractChannelMapping."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCallbackMapping()
    self.other = QCallbackMapping()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractChannelMapping::tr(const char *s,
    #      const char *c, int n)
    self.assertAnswer(
        QAbstractChannelMapping.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractChannelMapping.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractChannelMapping.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractChannelMapping.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject
    #      *Qt3DAnimation::QAbstractChannelMapping::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())
