"""
TestQAuthenticator asks each function of QAuthenticator what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash, QVariant
from cutienator.QtNetwork import QAuthenticator

from tests.charon_test import CharonTest


class TestQAuthenticator(CharonTest):
  """The functions of QAuthenticator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAuthenticator()
    self.other = QAuthenticator()

  def test_user(self) -> None:
    """What 'user' answers."""
    one, other = self.one, self.other
    #  QString QAuthenticator::user() const
    self.assertAnswer(one.user(), '')
    self.assertAnswer(other.user(), '')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QAuthenticator::password() const
    self.assertAnswer(one.password(), '')
    self.assertAnswer(other.password(), '')

  def test_realm(self) -> None:
    """What 'realm' answers."""
    one, other = self.one, self.other
    #  QString QAuthenticator::realm() const
    self.assertAnswer(one.realm(), '')
    self.assertAnswer(other.realm(), '')

  def test_option(self) -> None:
    """What 'option' answers."""
    one, other = self.one, self.other
    #  QVariant QAuthenticator::option(const QString &opt) const
    self.assertAnswer(one.option('Hello World'), QVariant())
    self.assertAnswer(other.option('abcdefgh'), QVariant())

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  QVariantHash QAuthenticator::options() const
    self.assertAnswer(one.options(), QHash[str, QVariant]({}))
    self.assertAnswer(other.options(), QHash[str, QVariant]({}))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QAuthenticator::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_set_user(self) -> None:
    """What 'setUser' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::setUser(const QString &user)
    one.setUser('Hello World')
    self.assertAnswer(one.user(), 'Hello World')
    self.assertAnswer(one.isNull(), False)
    other.setUser('abcdefgh')
    self.assertAnswer(other.user(), 'abcdefgh')
    self.assertAnswer(other.isNull(), False)

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::setPassword(const QString &password)
    one.setPassword('Hello World')
    self.assertAnswer(one.password(), 'Hello World')
    self.assertAnswer(one.isNull(), False)
    other.setPassword('abcdefgh')
    self.assertAnswer(other.password(), 'abcdefgh')
    self.assertAnswer(other.isNull(), False)

  def test_set_realm(self) -> None:
    """What 'setRealm' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::setRealm(const QString &realm)
    one.setRealm('Hello World')
    self.assertAnswer(one.realm(), 'Hello World')
    self.assertAnswer(one.isNull(), False)
    other.setRealm('abcdefgh')
    self.assertAnswer(other.realm(), 'abcdefgh')
    self.assertAnswer(other.isNull(), False)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::setOption(const QString &opt, const QVariant
    #      &value)
    one.setOption('Hello World', QVariant(5))
    self.assertAnswer(
        one.options(), QHash[str, QVariant]({'Hello World': QVariant(5)}))
    self.assertAnswer(one.isNull(), False)
    other.setOption('abcdefgh', QVariant('12'))
    self.assertAnswer(
        other.options(), QHash[str, QVariant]({'abcdefgh': QVariant('12')}))
    self.assertAnswer(other.isNull(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QAuthenticator::operator==(const QAuthenticator &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QAuthenticator(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QAuthenticator::operator!=(const QAuthenticator &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QAuthenticator(), False)

  def test_made(self) -> None:
    """What a new QAuthenticator answers."""
    one, other = self.one, self.other
    #  QAuthenticator::QAuthenticator()
    made = QAuthenticator()
    #  QAuthenticator::QAuthenticator(const QAuthenticator &other)
    made = QAuthenticator(other)
    made = QAuthenticator(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::detach()
    one.detach()
    self.assertAnswer(one.isNull(), False)
    other.detach()
    self.assertAnswer(other.isNull(), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QAuthenticator::clear()
    one.clear()
    self.assertAnswer(one.isNull(), False)
    other.clear()
    self.assertAnswer(other.isNull(), False)
