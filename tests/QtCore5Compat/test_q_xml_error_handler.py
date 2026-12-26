"""
TestQXmlErrorHandler asks each function of QXmlErrorHandler what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDefaultHandler, QXmlErrorHandler
from cutienator.QtCore5Compat import QXmlParseException

from tests.charon_test import CharonTest


class TestQXmlErrorHandler(CharonTest):
  """The functions of QXmlErrorHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlErrorHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_warning(self) -> None:
    """What 'warning' answers."""
    one, other = self.one, self.other
    #  bool QXmlErrorHandler::warning(const QXmlParseException &exception)
    self.assertAnswer(
        one.warning(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.warning(QXmlParseException()), True)
    self.assertAnswer(
        one.warning(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.warning(QXmlParseException()), True)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  bool QXmlErrorHandler::error(const QXmlParseException &exception)
    self.assertAnswer(
        one.error(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.error(QXmlParseException()), True)
    self.assertAnswer(
        one.error(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.error(QXmlParseException()), True)

  def test_fatal_error(self) -> None:
    """What 'fatalError' answers."""
    one, other = self.one, self.other
    #  bool QXmlErrorHandler::fatalError(const QXmlParseException &exception)
    self.assertAnswer(
        one.fatalError(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.fatalError(QXmlParseException()), True)
    self.assertAnswer(
        one.fatalError(
            QXmlParseException('Hello World', 2, 3, 'abcdefgh', 'x=1; y=2')),
        True)
    self.assertAnswer(other.fatalError(QXmlParseException()), True)

class TestQXmlErrorHandlerOfQt(TestQXmlErrorHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
