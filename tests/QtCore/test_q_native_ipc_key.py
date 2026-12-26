"""
TestQNativeIpcKey asks each function of QNativeIpcKey what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QNativeIpcKey

from tests.charon_test import CharonTest


class TestQNativeIpcKey(CharonTest):
  """The functions of QNativeIpcKey."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV)
    self.other = QNativeIpcKey()

  def test_legacy_default_type_for_os(self) -> None:
    """What 'legacyDefaultTypeForOs' answers."""
    #  Type QNativeIpcKey::legacyDefaultTypeForOs()
    self.assertAnswer(
        QNativeIpcKey.legacyDefaultTypeForOs(), QNativeIpcKey.Type.SystemV)

  def test_from_string(self) -> None:
    """What 'fromString' answers."""
    #  QNativeIpcKey QNativeIpcKey::fromString(const QString &string)
    given = QNativeIpcKey.fromString('Hello World')
    self.assertIs(type(given), QNativeIpcKey)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), QNativeIpcKey.Type(0))
    self.assertAnswer(given.toString(), '')
    given = QNativeIpcKey.fromString('abcdefgh')
    self.assertIs(type(given), QNativeIpcKey)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), QNativeIpcKey.Type(0))
    self.assertAnswer(given.toString(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QNativeIpcKey::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QNativeIpcKey::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QNativeIpcKey::type() const
    self.assertAnswer(one.type(), QNativeIpcKey.Type.SystemV)
    self.assertAnswer(other.type(), QNativeIpcKey.Type.PosixRealtime)

  def test_native_key(self) -> None:
    """What 'nativeKey' answers."""
    one, other = self.one, self.other
    #  QString QNativeIpcKey::nativeKey() const
    self.assertAnswer(one.nativeKey(), 'Hello World')
    self.assertAnswer(other.nativeKey(), '')

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QNativeIpcKey::toString() const
    self.assertAnswer(one.toString(), 'systemv:Hello World')
    self.assertAnswer(other.toString(), 'posix:')

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QNativeIpcKey::setType(Type type)
    one.setType(QNativeIpcKey.Type.SystemV)
    other.setType(QNativeIpcKey.Type.Windows)
    self.assertAnswer(other.type(), QNativeIpcKey.Type.Windows)
    self.assertAnswer(other.toString(), 'windows:')

  def test_set_native_key(self) -> None:
    """What 'setNativeKey' answers."""
    one, other = self.one, self.other
    #  void QNativeIpcKey::setNativeKey(const QString &newKey)
    one.setNativeKey('Hello World')
    other.setNativeKey('abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.nativeKey(), 'abcdefgh')
    self.assertAnswer(other.toString(), 'posix:abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV),
        True)

  def test_made(self) -> None:
    """What a new QNativeIpcKey answers."""
    one, other = self.one, self.other
    #  QNativeIpcKey::QNativeIpcKey()
    made = QNativeIpcKey()
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.type(), QNativeIpcKey.Type.PosixRealtime)
    self.assertAnswer(made.nativeKey(), '')
    self.assertAnswer(made.toString(), 'posix:')
    #  QNativeIpcKey::QNativeIpcKey(Type type)
    made = QNativeIpcKey(QNativeIpcKey.Type.SystemV)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.nativeKey(), '')
    self.assertAnswer(made.toString(), 'systemv:')
    made = QNativeIpcKey(QNativeIpcKey.Type.Windows)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.type(), QNativeIpcKey.Type.Windows)
    self.assertAnswer(made.nativeKey(), '')
    self.assertAnswer(made.toString(), 'windows:')
    #  QNativeIpcKey::QNativeIpcKey(const QString &k, Type type)
    made = QNativeIpcKey('Hello World', QNativeIpcKey.Type.SystemV)
    made = QNativeIpcKey('abcdefgh', QNativeIpcKey.Type.Windows)
    self.assertAnswer(made.type(), QNativeIpcKey.Type.Windows)
    self.assertAnswer(made.nativeKey(), 'abcdefgh')
    self.assertAnswer(made.toString(), 'windows:abcdefgh')
    made = QNativeIpcKey('Hello World')
    self.assertAnswer(made.type(), QNativeIpcKey.Type.PosixRealtime)
    self.assertAnswer(made.toString(), 'posix:Hello World')
    #  QNativeIpcKey::QNativeIpcKey(const QNativeIpcKey &other)
    made = QNativeIpcKey(other)
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.type(), QNativeIpcKey.Type.PosixRealtime)
    self.assertAnswer(made.nativeKey(), '')
    self.assertAnswer(made.toString(), 'posix:')
    made = QNativeIpcKey(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNativeIpcKey::swap(QNativeIpcKey &other)
    one.swap(other)
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(one.type(), QNativeIpcKey.Type.PosixRealtime)
    self.assertAnswer(one.nativeKey(), '')
    self.assertAnswer(one.toString(), 'posix:')
    other.swap(one)
