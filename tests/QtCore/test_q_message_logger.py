"""
TestQMessageLogger asks each function of QMessageLogger what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDebug, QLoggingCategory, QMessageLogger

from tests.charon_test import CharonTest


class TestQMessageLogger(CharonTest):
  """The functions of QMessageLogger."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageLogger()
    self.other = QMessageLogger()

  def test_debug(self) -> None:
    """What 'debug' answers."""
    one, other = self.one, self.other
    #  QDebug QMessageLogger::debug() const
    given = one.debug()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    given = other.debug()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    #  QDebug QMessageLogger::debug(const QLoggingCategory &cat) const
    given = other.debug(QLoggingCategory('abcdefgh'))
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)

  def test_info(self) -> None:
    """What 'info' answers."""
    one, other = self.one, self.other
    #  QDebug QMessageLogger::info() const
    given = one.info()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    given = other.info()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    #  QDebug QMessageLogger::info(const QLoggingCategory &cat) const
    given = other.info(QLoggingCategory('abcdefgh'))
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)

  def test_warning(self) -> None:
    """What 'warning' answers."""
    one, other = self.one, self.other
    #  QDebug QMessageLogger::warning() const
    given = one.warning()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    given = other.warning()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    #  QDebug QMessageLogger::warning(const QLoggingCategory &cat) const
    given = other.warning(QLoggingCategory('abcdefgh'))
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)

  def test_critical(self) -> None:
    """What 'critical' answers."""
    one, other = self.one, self.other
    #  QDebug QMessageLogger::critical() const
    given = one.critical()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    given = other.critical()
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)
    #  QDebug QMessageLogger::critical(const QLoggingCategory &cat) const
    given = other.critical(QLoggingCategory('abcdefgh'))
    self.assertIs(type(given), QDebug)
    self.assertAnswer(given.autoInsertSpaces(), True)
    self.assertAnswer(given.quoteStrings(), True)

  def test_made(self) -> None:
    """What a new QMessageLogger answers."""
    #  QMessageLogger::QMessageLogger()
    made = QMessageLogger()
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function)
    made = QMessageLogger('Hello World', 2, 'abcdefgh')
    made = QMessageLogger('abcdefgh', 3, 'x=1; y=2')
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function, const char *category)
    made = QMessageLogger('Hello World', 2, 'abcdefgh', 'x=1; y=2')
    made = QMessageLogger('abcdefgh', 3, 'x=1; y=2', 'Hello World')
