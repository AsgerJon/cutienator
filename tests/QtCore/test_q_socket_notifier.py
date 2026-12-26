"""
TestQSocketNotifier asks each function of QSocketNotifier what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QSocketNotifier

from tests.charon_test import CharonTest


class TestQSocketNotifier(CharonTest):
  """The functions of QSocketNotifier."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSocketNotifier(QSocketNotifier.Type.Write)
    self.other = QSocketNotifier(QSocketNotifier.Type.Exception)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSocketNotifier::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSocketNotifier.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSocketNotifier.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSocketNotifier.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSocketNotifier.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSocketNotifier::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_socket(self) -> None:
    """What 'socket' answers."""
    one, other = self.one, self.other
    #  qintptr QSocketNotifier::socket() const
    self.assertAnswer(one.socket(), -1)
    self.assertAnswer(other.socket(), -1)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QSocketNotifier::type() const
    self.assertAnswer(one.type(), QSocketNotifier.Type.Write)
    self.assertAnswer(other.type(), QSocketNotifier.Type.Exception)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSocketNotifier::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSocketNotifier::isEnabled() const
    self.assertAnswer(one.isEnabled(), False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QSocketNotifier::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)

  def test_made(self) -> None:
    """What a new QSocketNotifier answers."""
    #  QSocketNotifier::QSocketNotifier(Type a0, QObject *parent)
    parent = QObject()
    made = QSocketNotifier(QSocketNotifier.Type.Write, parent)
    parent2 = QObject()
    made = QSocketNotifier(QSocketNotifier.Type.Exception, parent2)
    self.assertAnswer(made.type(), QSocketNotifier.Type.Exception)
    made = QSocketNotifier(QSocketNotifier.Type.Write)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSocketNotifier::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

class TestQSocketNotifierOfQt(TestQSocketNotifier):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
