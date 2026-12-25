"""
TestQWebEngineUrlScheme asks each function of QWebEngineUrlScheme what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineUrlScheme

from tests.charon_test import CharonTest


class TestQWebEngineUrlScheme(CharonTest):
  """The functions of QWebEngineUrlScheme."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineUrlScheme(QByteArray(b'Hello World'))
    self.other = QWebEngineUrlScheme()

  def test_scheme_by_name(self) -> None:
    """What 'schemeByName' answers."""
    #  QWebEngineUrlScheme QWebEngineUrlScheme::schemeByName(const QByteArray
    #      &name)
    given = QWebEngineUrlScheme.schemeByName(QByteArray(b'Hello World'))
    self.assertIs(type(given), QWebEngineUrlScheme)
    given = QWebEngineUrlScheme.schemeByName(QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QWebEngineUrlScheme)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QByteArray QWebEngineUrlScheme::name() const
    self.assertAnswer(one.name(), QByteArray(b'hello world'))
    self.assertAnswer(other.name(), QByteArray(b''))

  def test_syntax(self) -> None:
    """What 'syntax' answers."""
    one, other = self.one, self.other
    #  Syntax QWebEngineUrlScheme::syntax() const
    self.assertAnswer(one.syntax(), QWebEngineUrlScheme.Syntax.Path)
    self.assertAnswer(other.syntax(), QWebEngineUrlScheme.Syntax.Path)

  def test_default_port(self) -> None:
    """What 'defaultPort' answers."""
    one, other = self.one, self.other
    #  int QWebEngineUrlScheme::defaultPort() const
    self.assertAnswer(one.defaultPort(), -1)
    self.assertAnswer(other.defaultPort(), -1)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QWebEngineUrlScheme::flags() const
    self.assertAnswer(one.flags(), QWebEngineUrlScheme.Flags(0))
    self.assertAnswer(other.flags(), QWebEngineUrlScheme.Flags(0))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QWebEngineUrlScheme::setName(const QByteArray &newValue)
    one.setName(QByteArray(b'Hello World'))
    other.setName(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.name(), QByteArray(b'abcdefgh'))

  def test_set_syntax(self) -> None:
    """What 'setSyntax' answers."""
    one, other = self.one, self.other
    #  void QWebEngineUrlScheme::setSyntax(Syntax newValue)
    one.setSyntax(QWebEngineUrlScheme.Syntax.HostAndPort)
    self.assertAnswer(one.syntax(), QWebEngineUrlScheme.Syntax.HostAndPort)
    other.setSyntax(QWebEngineUrlScheme.Syntax.Path)

  def test_set_default_port(self) -> None:
    """What 'setDefaultPort' answers."""
    one, other = self.one, self.other
    #  void QWebEngineUrlScheme::setDefaultPort(int newValue)
    one.setDefaultPort(2)
    self.assertAnswer(one.defaultPort(), 2)
    other.setDefaultPort(3)
    self.assertAnswer(other.defaultPort(), 3)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QWebEngineUrlScheme::setFlags(Flags newValue)
    one.setFlags(QWebEngineUrlScheme.Flags.SecureScheme)
    self.assertAnswer(one.flags(), QWebEngineUrlScheme.Flags.SecureScheme)
    other.setFlags(QWebEngineUrlScheme.Flags.FetchApiAllowed)
    self.assertAnswer(
        other.flags(), QWebEngineUrlScheme.Flags.FetchApiAllowed)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineUrlScheme::operator==(const QWebEngineUrlScheme &that)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QWebEngineUrlScheme(QByteArray(b'Hello World')), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineUrlScheme::operator!=(const QWebEngineUrlScheme &that)
    #      const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QWebEngineUrlScheme(QByteArray(b'Hello World')), True)

  def test_made(self) -> None:
    """What a new QWebEngineUrlScheme answers."""
    one, other = self.one, self.other
    #  QWebEngineUrlScheme::QWebEngineUrlScheme()
    made = QWebEngineUrlScheme()
    self.assertAnswer(made.name(), QByteArray(b''))
    #  QWebEngineUrlScheme::QWebEngineUrlScheme(const QByteArray &name)
    made = QWebEngineUrlScheme(QByteArray(b'Hello World'))
    made = QWebEngineUrlScheme(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.name(), QByteArray(b'abcdefgh'))
    #  QWebEngineUrlScheme::QWebEngineUrlScheme(const QWebEngineUrlScheme
    #      &that)
    made = QWebEngineUrlScheme(other)
    self.assertAnswer(made.name(), QByteArray(b''))
    made = QWebEngineUrlScheme(one)
