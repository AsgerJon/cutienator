"""
TestLoggerWarningId asks each function of LoggerWarningId what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import LoggerWarningId

from tests.charon_test import CharonTest


class TestLoggerWarningId(CharonTest):
  """The functions of LoggerWarningId."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = LoggerWarningId('Hello World')
    self.other = LoggerWarningId('abcdefgh')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QAnyStringView QQmlSA::LoggerWarningId::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const LoggerWarningId &a, const LoggerWarningId &b)
    self.assertAnswer(one == LoggerWarningId('Hello World'), True)
    self.assertAnswer(other == LoggerWarningId('abcdefgh'), True)
    self.assertAnswer(one == LoggerWarningId('Hello World'), True)
    self.assertAnswer(other == LoggerWarningId('abcdefgh'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const LoggerWarningId &a, const LoggerWarningId &b)
    self.assertAnswer(one != LoggerWarningId('Hello World'), False)
    self.assertAnswer(other != LoggerWarningId('abcdefgh'), False)
    self.assertAnswer(one != LoggerWarningId('Hello World'), False)
    self.assertAnswer(other != LoggerWarningId('abcdefgh'), False)

  def test_made(self) -> None:
    """What a new LoggerWarningId answers."""
    one, other = self.one, self.other
    #  QQmlSA::LoggerWarningId::LoggerWarningId(QAnyStringView name)
    made = LoggerWarningId('Hello World')
    made = LoggerWarningId('abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')
    #  QQmlSA::LoggerWarningId::LoggerWarningId(const QQmlSA::LoggerWarningId
    #      &other)
    made = LoggerWarningId(other)
    self.assertAnswer(made.name(), 'abcdefgh')
    made = LoggerWarningId(one)
