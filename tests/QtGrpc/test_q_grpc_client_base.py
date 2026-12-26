"""
TestQGrpcClientBase asks each function of QGrpcClientBase what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QLatin1String, QObject
from cutienator.QtGrpc import QGrpcClientBase

from tests.charon_test import CharonTest


class TestQGrpcClientBase(CharonTest):
  """The functions of QGrpcClientBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGrpcClientBase(QLatin1String('Hello World'))
    self.other = QGrpcClientBase(QLatin1String('abcdefgh'))

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGrpcClientBase::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGrpcClientBase.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGrpcClientBase.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGrpcClientBase.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGrpcClientBase.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGrpcClientBase::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QGrpcClientBase answers."""
    #  QGrpcClientBase::QGrpcClientBase(QLatin1StringView service, QObject
    #      *parent)
    parent = QObject()
    made = QGrpcClientBase(QLatin1String('Hello World'), parent)
    parent2 = QObject()
    made = QGrpcClientBase(QLatin1String('abcdefgh'), parent2)
    made = QGrpcClientBase(QLatin1String('Hello World'))

  def test_channel_changed(self) -> None:
    """What 'channelChanged' answers."""
    one, other = self.one, self.other
    #  void QGrpcClientBase::channelChanged()
    self.assertEmits(one.channelChanged, (), ())
    self.assertEmits(other.channelChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGrpcClientBase::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQGrpcClientBaseOfQt(TestQGrpcClientBase):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
