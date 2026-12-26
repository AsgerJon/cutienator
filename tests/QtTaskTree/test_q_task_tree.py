"""
TestQTaskTree asks each function of QTaskTree what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtTaskTree import QTaskTree

from tests.charon_test import CharonTest


class TestQTaskTree(CharonTest):
  """The functions of QTaskTree."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTaskTree()
    self.other = QTaskTree()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QtTaskTree::QTaskTree::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTaskTree.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTaskTree.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTaskTree.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTaskTree.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QtTaskTree::QTaskTree::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QTaskTree::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_async_count(self) -> None:
    """What 'asyncCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QTaskTree::asyncCount() const
    self.assertAnswer(one.asyncCount(), 0)
    self.assertAnswer(other.asyncCount(), 0)

  def test_task_count(self) -> None:
    """What 'taskCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QTaskTree::taskCount() const
    self.assertAnswer(one.taskCount(), 0)
    self.assertAnswer(other.taskCount(), 0)

  def test_progress_maximum(self) -> None:
    """What 'progressMaximum' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QTaskTree::progressMaximum() const
    self.assertAnswer(one.progressMaximum(), 0)
    self.assertAnswer(other.progressMaximum(), 0)

  def test_progress_value(self) -> None:
    """What 'progressValue' answers."""
    one, other = self.one, self.other
    #  qsizetype QtTaskTree::QTaskTree::progressValue() const
    self.assertAnswer(one.progressValue(), 0)
    self.assertAnswer(other.progressValue(), 0)

  def test_made(self) -> None:
    """What a new QTaskTree answers."""
    #  QtTaskTree::QTaskTree::QTaskTree()
    made = QTaskTree()
    #  QtTaskTree::QTaskTree::QTaskTree(QObject *parent)
    parent3 = QObject()
    made = QTaskTree(parent3)
    parent4 = QObject()
    made = QTaskTree(parent4)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTree::start()
    one.start()
    other.start()

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTree::cancel()
    one.cancel()
    other.cancel()

  def test_started(self) -> None:
    """What 'started' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTree::started()
    self.assertEmits(one.started, (), ())
    self.assertEmits(other.started, (), ())

  def test_async_count_changed(self) -> None:
    """What 'asyncCountChanged' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTree::asyncCountChanged(qsizetype count)
    self.assertEmits(one.asyncCountChanged, (2,), (2,))
    self.assertEmits(other.asyncCountChanged, (3,), (3,))

  def test_progress_value_changed(self) -> None:
    """What 'progressValueChanged' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTree::progressValueChanged(qsizetype value)
    self.assertEmits(one.progressValueChanged, (2,), (2,))
    self.assertEmits(other.progressValueChanged, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QtTaskTree::QTaskTree::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQTaskTreeOfQt(TestQTaskTree):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
