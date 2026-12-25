"""
TestQAnimationDriver asks each function of QAnimationDriver what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAnimationDriver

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
