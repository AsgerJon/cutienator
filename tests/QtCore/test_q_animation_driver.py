"""
TestQAnimationDriver asks each function of QAnimationDriver what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAnimationDriver, QObject

from tests.charon_test import CharonTest


class TestQAnimationDriver(CharonTest):
  """The functions of QAnimationDriver."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationDriver()
    self.other = QAnimationDriver()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAnimationDriver::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAnimationDriver.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnimationDriver.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnimationDriver.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnimationDriver.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAnimationDriver::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_running(self) -> None:
    """What 'isRunning' answers."""
    one, other = self.one, self.other
    #  bool QAnimationDriver::isRunning() const
    self.assertAnswer(one.isRunning(), False)
    self.assertAnswer(other.isRunning(), False)

  def test_elapsed(self) -> None:
    """What 'elapsed' answers."""
    one, other = self.one, self.other
    #  qint64 QAnimationDriver::elapsed() const
    self.assertAnswer(one.elapsed(), 0)
    self.assertAnswer(other.elapsed(), 0)

  def test_made(self) -> None:
    """What a new QAnimationDriver answers."""
    #  QAnimationDriver::QAnimationDriver(QObject *parent)
    parent = QObject()
    made = QAnimationDriver(parent)
    parent2 = QObject()
    made = QAnimationDriver(parent2)
    made = QAnimationDriver()

  def test_advance(self) -> None:
    """What 'advance' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::advance()
    one.advance()
    other.advance()

  def test_install(self) -> None:
    """What 'install' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::install()
    one.install()
    self.assertAnswer(one.isRunning(), True)
    other.install()

  def test_uninstall(self) -> None:
    """What 'uninstall' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::uninstall()
    one.uninstall()
    other.uninstall()

  def test_started(self) -> None:
    """What 'started' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::started()
    self.assertEmits(one.started, (), ())
    self.assertEmits(other.started, (), ())

  def test_stopped(self) -> None:
    """What 'stopped' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::stopped()
    self.assertEmits(one.stopped, (), ())
    self.assertEmits(other.stopped, (), ())

  def test_advance_animation(self) -> None:
    """What 'advanceAnimation' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::advanceAnimation()
    one.advanceAnimation()
    other.advanceAnimation()

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::start()
    one.start()
    self.assertAnswer(one.isRunning(), True)
    other.start()
    self.assertAnswer(other.isRunning(), True)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QAnimationDriver::stop()
    one.stop()
    other.stop()
