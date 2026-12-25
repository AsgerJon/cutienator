"""
TestQRemoteObjectPendingCallWatcher asks each function of
QRemoteObjectPendingCallWatcher what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtRemoteObjects import QRemoteObjectPendingCall
from cutienator.QtRemoteObjects import QRemoteObjectPendingCallWatcher

from tests.charon_test import CharonTest


class TestQRemoteObjectPendingCallWatcher(CharonTest):
  """The functions of QRemoteObjectPendingCallWatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectPendingCallWatcher(QRemoteObjectPendingCall())
    self.other = QRemoteObjectPendingCallWatcher(QRemoteObjectPendingCall())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRemoteObjectPendingCallWatcher::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QRemoteObjectPendingCallWatcher.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QRemoteObjectPendingCallWatcher.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QRemoteObjectPendingCallWatcher.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRemoteObjectPendingCallWatcher.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRemoteObjectPendingCallWatcher::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectPendingCallWatcher::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_made(self) -> None:
    """What a new QRemoteObjectPendingCallWatcher answers."""
    #  QRemoteObjectPendingCallWatcher::QRemoteObjectPendingCallWatcher(const
    #      QRemoteObjectPendingCall &call, QObject *parent)
    parent = QObject()
    made = QRemoteObjectPendingCallWatcher(
        QRemoteObjectPendingCall(), parent)
    parent2 = QObject()
    made = QRemoteObjectPendingCallWatcher(
        QRemoteObjectPendingCall(), parent2)
    made = QRemoteObjectPendingCallWatcher(QRemoteObjectPendingCall())

  def test_wait_for_finished(self) -> None:
    """What 'waitForFinished' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectPendingCallWatcher::waitForFinished()
    one.waitForFinished()
    other.waitForFinished()
