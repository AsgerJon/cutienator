"""
TestQSslKeyingMaterial asks each function of QSslKeyingMaterial what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtNetwork import QSslKeyingMaterial

from tests.charon_test import CharonTest


class TestQSslKeyingMaterial(CharonTest):
  """The functions of QSslKeyingMaterial."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslKeyingMaterial(
        QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh'))
    self.other = QSslKeyingMaterial()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSslKeyingMaterial::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslKeyingMaterial::label() const
    self.assertAnswer(one.label(), QByteArray(b'Hello World'))
    self.assertAnswer(other.label(), QByteArray(b''))

  def test_context(self) -> None:
    """What 'context' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslKeyingMaterial::context() const
    self.assertAnswer(one.context(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.context(), QByteArray(b''))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QByteArray QSslKeyingMaterial::value() const
    self.assertAnswer(one.value(), QByteArray(b''))
    self.assertAnswer(other.value(), QByteArray(b''))

  def test_requested_size(self) -> None:
    """What 'requestedSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QSslKeyingMaterial::requestedSize() const
    self.assertAnswer(one.requestedSize(), 2)
    self.assertAnswer(other.requestedSize(), 0)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QSslKeyingMaterial QSslKeyingMaterial::clone() const
    given = one.clone()
    self.assertIs(type(given), QSslKeyingMaterial)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.label(), QByteArray(b'Hello World'))
    self.assertAnswer(given.context(), QByteArray(b'abcdefgh'))
    self.assertAnswer(given.requestedSize(), 2)
    given = other.clone()
    self.assertIs(type(given), QSslKeyingMaterial)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSslKeyingMaterial &lhs, const
    #      QSslKeyingMaterial &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSslKeyingMaterial(
            QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSslKeyingMaterial &lhs, const
    #      QSslKeyingMaterial &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSslKeyingMaterial(
            QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh')),
        True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QSslKeyingMaterial &keying)
    self.assertAnswer(
        self.debugged(one),
        'QSslKeyingMaterial("Hello World","abcdefgh", requested size: 2, ac'
        'tual size: 0) ')
    self.assertAnswer(
        self.debugged(other),
        'QSslKeyingMaterial("","", requested size: 0, actual size: 0) ')

  def test_made(self) -> None:
    """What a new QSslKeyingMaterial answers."""
    one, other = self.one, self.other
    #  QSslKeyingMaterial::QSslKeyingMaterial()
    made = QSslKeyingMaterial()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.label(), QByteArray(b''))
    self.assertAnswer(made.context(), QByteArray(b''))
    self.assertAnswer(made.requestedSize(), 0)
    #  QSslKeyingMaterial::QSslKeyingMaterial(const QByteArray &label,
    #      qsizetype size)
    made = QSslKeyingMaterial(QByteArray(b'Hello World'), 2)
    self.assertAnswer(made.context(), QByteArray(b''))
    made = QSslKeyingMaterial(QByteArray(b'abcdefgh'), 3)
    self.assertAnswer(made.label(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.context(), QByteArray(b''))
    self.assertAnswer(made.requestedSize(), 3)
    #  QSslKeyingMaterial::QSslKeyingMaterial(const QByteArray &label,
    #      qsizetype size, const QByteArray &context)
    made = QSslKeyingMaterial(
        QByteArray(b'Hello World'), 2, QByteArray(b'abcdefgh'))
    made = QSslKeyingMaterial(
        QByteArray(b'abcdefgh'), 3, QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.label(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.context(), QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.requestedSize(), 3)
    #  QSslKeyingMaterial::QSslKeyingMaterial(const QSslKeyingMaterial
    #      &other)
    made = QSslKeyingMaterial(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.label(), QByteArray(b''))
    self.assertAnswer(made.context(), QByteArray(b''))
    self.assertAnswer(made.requestedSize(), 0)
    made = QSslKeyingMaterial(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslKeyingMaterial::swap(QSslKeyingMaterial &other)
    one.swap(other)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.label(), QByteArray(b''))
    self.assertAnswer(one.context(), QByteArray(b''))
    self.assertAnswer(one.requestedSize(), 0)
    other.swap(one)
