"""
TestQDBusAbstractAdaptor asks each function of QDBusAbstractAdaptor what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDBus import QDBusAbstractAdaptor

from tests.charon_test import CharonTest


class TestQDBusAbstractAdaptor(CharonTest):
  """The functions of QDBusAbstractAdaptor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusAbstractAdaptor(QObject())
    self.other = QDBusAbstractAdaptor(QObject())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDBusAbstractAdaptor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDBusAbstractAdaptor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDBusAbstractAdaptor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDBusAbstractAdaptor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDBusAbstractAdaptor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDBusAbstractAdaptor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_auto_relay_signals(self) -> None:
    """What 'autoRelaySignals' answers."""
    one, other = self.one, self.other
    #  bool QDBusAbstractAdaptor::autoRelaySignals() const
    self.assertAnswer(one.autoRelaySignals(), False)
    self.assertAnswer(other.autoRelaySignals(), False)

  def test_set_auto_relay_signals(self) -> None:
    """What 'setAutoRelaySignals' answers."""
    one, other = self.one, self.other
    #  void QDBusAbstractAdaptor::setAutoRelaySignals(bool enable)
    one.setAutoRelaySignals(True)
    other.setAutoRelaySignals(False)

  def test_made(self) -> None:
    """What a new QDBusAbstractAdaptor answers."""
    #  QDBusAbstractAdaptor::QDBusAbstractAdaptor(QObject *parent)
    parent3 = QObject()
    made = QDBusAbstractAdaptor(parent3)
    parent4 = QObject()
    made = QDBusAbstractAdaptor(parent4)
