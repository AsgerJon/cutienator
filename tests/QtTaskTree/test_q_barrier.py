"""
TestQBarrier asks each function of QBarrier what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtTaskTree import QBarrier

from tests.charon_test import CharonTest


class TestQBarrier(CharonTest):
  """The functions of QBarrier."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarrier()
    self.other = QBarrier()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QtTaskTree::QBarrier::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarrier.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBarrier.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarrier.tr('Hello World'), 'Hello World')
    self.assertAnswer(QBarrier.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QtTaskTree::QBarrier::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_limit(self) -> None:
    """What 'limit' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QBarrier::limit() const
    self.assertAnswer(one.limit(), 1)
    self.assertAnswer(other.limit(), 1)

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QBarrier::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_current(self) -> None:
    """What 'current' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QBarrier::current() const
    self.assertAnswer(one.current(), -1)
    self.assertAnswer(other.current(), -1)

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  std::optional<DoneResult> QtTaskTree::QBarrier::result() const
    one.result()
    other.result()

  def test_set_limit(self) -> None:
    """What 'setLimit' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QBarrier::setLimit(qsizetype value)
    one.setLimit(2)
    self.assertAnswer(one.limit(), 2)
    other.setLimit(3)
    self.assertAnswer(other.limit(), 3)

  def test_made(self) -> None:
    """What a new QBarrier answers."""
    #  QtTaskTree::QBarrier::QBarrier()
    made = QBarrier()
    #  QtTaskTree::QBarrier::QBarrier(QObject *parent)
    parent3 = QObject()
    made = QBarrier(parent3)
    parent4 = QObject()
    made = QBarrier(parent4)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QBarrier::start()
    one.start()
    self.assertAnswer(one.isRunning(), True)
    self.assertAnswer(one.current(), 0)
    other.start()
    self.assertAnswer(other.isRunning(), True)
    self.assertAnswer(other.current(), 0)

  def test_advance(self) -> None:
    """What 'advance' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QBarrier::advance()
    one.advance()
    other.advance()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QBarrier::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQBarrierOfQt(TestQBarrier):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
