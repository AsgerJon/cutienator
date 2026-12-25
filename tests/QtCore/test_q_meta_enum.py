"""
TestQMetaEnum asks each function of QMetaEnum what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMetaEnum, QMetaType

from tests.charon_test import CharonTest


class TestQMetaEnum(CharonTest):
  """The functions of QMetaEnum."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaEnum()
    self.other = QMetaEnum()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  const char *QMetaEnum::name() const
    one.name()
    other.name()

  def test_enum_name(self) -> None:
    """What 'enumName' answers."""
    one, other = self.one, self.other
    #  const char *QMetaEnum::enumName() const
    one.enumName()
    other.enumName()

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaEnum::metaType() const
    self.assertAnswer(one.metaType(), QMetaType())
    self.assertAnswer(other.metaType(), QMetaType())

  def test_is_flag(self) -> None:
    """What 'isFlag' answers."""
    one, other = self.one, self.other
    #  bool QMetaEnum::isFlag() const
    self.assertAnswer(one.isFlag(), False)
    self.assertAnswer(other.isFlag(), False)

  def test_is_scoped(self) -> None:
    """What 'isScoped' answers."""
    one, other = self.one, self.other
    #  bool QMetaEnum::isScoped() const
    self.assertAnswer(one.isScoped(), False)
    self.assertAnswer(other.isScoped(), False)

  def test_is64_bit(self) -> None:
    """What 'is64Bit' answers."""
    one, other = self.one, self.other
    #  bool QMetaEnum::is64Bit() const
    self.assertAnswer(one.is64Bit(), False)
    self.assertAnswer(other.is64Bit(), False)

  def test_key_count(self) -> None:
    """What 'keyCount' answers."""
    one, other = self.one, self.other
    #  int QMetaEnum::keyCount() const
    self.assertAnswer(one.keyCount(), 0)
    self.assertAnswer(other.keyCount(), 0)

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  const char *QMetaEnum::key(int index) const
    one.key(2)
    other.key(3)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  int QMetaEnum::value(int index) const
    self.assertAnswer(one.value(2), -1)
    self.assertAnswer(other.value(3), -1)

  def test_value64(self) -> None:
    """What 'value64' answers."""
    one, other = self.one, self.other
    #  std::optional<quint64> QMetaEnum::value64(int index) const
    one.value64(2)
    other.value64(3)

  def test_scope(self) -> None:
    """What 'scope' answers."""
    one, other = self.one, self.other
    #  const char *QMetaEnum::scope() const
    one.scope()
    other.scope()

  def test_key_to_value(self) -> None:
    """What 'keyToValue' answers."""
    one, other = self.one, self.other
    #  int QMetaEnum::keyToValue(const char *key, bool *ok) const
    self.assertAnswer(one.keyToValue('Hello World'), (-1, False))
    self.assertAnswer(other.keyToValue('abcdefgh'), (-1, False))

  def test_keys_to_value(self) -> None:
    """What 'keysToValue' answers."""
    one, other = self.one, self.other
    #  int QMetaEnum::keysToValue(const char *keys, bool *ok) const
    self.assertAnswer(one.keysToValue('Hello World'), (-1, False))
    self.assertAnswer(other.keysToValue('abcdefgh'), (-1, False))

  def test_key_to_value64(self) -> None:
    """What 'keyToValue64' answers."""
    one, other = self.one, self.other
    #  std::optional<quint64> QMetaEnum::keyToValue64(const char *key) const
    one.keyToValue64('Hello World')
    other.keyToValue64('abcdefgh')

  def test_keys_to_value64(self) -> None:
    """What 'keysToValue64' answers."""
    one, other = self.one, self.other
    #  std::optional<quint64> QMetaEnum::keysToValue64(const char *keys)
    #      const
    one.keysToValue64('Hello World')
    other.keysToValue64('abcdefgh')

  def test_value_to_key(self) -> None:
    """What 'valueToKey' answers."""
    one, other = self.one, self.other
    #  const char *QMetaEnum::valueToKey(quint64 value) const
    one.valueToKey(2)
    other.valueToKey(3)

  def test_value_to_keys(self) -> None:
    """What 'valueToKeys' answers."""
    one, other = self.one, self.other
    #  QByteArray QMetaEnum::valueToKeys(quint64 value) const
    self.assertAnswer(one.valueToKeys(2), QByteArray(b''))
    self.assertAnswer(other.valueToKeys(3), QByteArray(b''))

  def test_enclosing_meta_object(self) -> None:
    """What 'enclosingMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMetaEnum::enclosingMetaObject() const
    self.assertIsNone(one.enclosingMetaObject())
    self.assertIsNone(other.enclosingMetaObject())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMetaEnum::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QMetaEnum answers."""
    one, other = self.one, self.other
    #  QMetaEnum::QMetaEnum()
    made = QMetaEnum()
    #  QMetaEnum::QMetaEnum(const QMetaEnum &other)
    made = QMetaEnum(other)
    made = QMetaEnum(one)
