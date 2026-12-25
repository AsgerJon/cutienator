"""
TestQLoggingCategory asks each function of QLoggingCategory what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLoggingCategory

from tests.charon_test import CharonTest


class TestQLoggingCategory(CharonTest):
  """The functions of QLoggingCategory."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLoggingCategory('Hello World')
    self.other = QLoggingCategory('abcdefgh')

  def test_default_category(self) -> None:
    """What 'defaultCategory' answers."""
    #  QLoggingCategory *QLoggingCategory::defaultCategory()
    self.assertIsNotNone(QLoggingCategory.defaultCategory())

  def test_is_debug_enabled(self) -> None:
    """What 'isDebugEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLoggingCategory::isDebugEnabled() const
    self.assertAnswer(one.isDebugEnabled(), True)
    self.assertAnswer(other.isDebugEnabled(), True)

  def test_is_info_enabled(self) -> None:
    """What 'isInfoEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLoggingCategory::isInfoEnabled() const
    self.assertAnswer(one.isInfoEnabled(), True)
    self.assertAnswer(other.isInfoEnabled(), True)

  def test_is_warning_enabled(self) -> None:
    """What 'isWarningEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLoggingCategory::isWarningEnabled() const
    self.assertAnswer(one.isWarningEnabled(), True)
    self.assertAnswer(other.isWarningEnabled(), True)

  def test_is_critical_enabled(self) -> None:
    """What 'isCriticalEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLoggingCategory::isCriticalEnabled() const
    self.assertAnswer(one.isCriticalEnabled(), True)
    self.assertAnswer(other.isCriticalEnabled(), True)

  def test_category_name(self) -> None:
    """What 'categoryName' answers."""
    one, other = self.one, self.other
    #  const char *QLoggingCategory::categoryName() const
    self.assertAnswer(one.categoryName(), 'Hello World')
    self.assertAnswer(other.categoryName(), 'abcdefgh')

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one, other = self.one, self.other
    #  QLoggingCategory &QLoggingCategory::operator()()
    one()
    other()

  def test_made(self) -> None:
    """What a new QLoggingCategory answers."""
    #  QLoggingCategory::QLoggingCategory(const char *category, QtMsgType
    #      severityLevel)
    made = QLoggingCategory('Hello World')
