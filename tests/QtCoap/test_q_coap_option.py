"""
TestQCoapOption asks each function of QCoapOption what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapOption
from cutienator.QtCore import QByteArray

from tests.charon_test import CharonTest


class TestQCoapOption(CharonTest):
  """The functions of QCoapOption."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapOption(
        QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World'))
    self.other = QCoapOption()

  def test_opaque_value(self) -> None:
    """What 'opaqueValue' answers."""
    one, other = self.one, self.other
    #  QByteArray QCoapOption::opaqueValue() const
    self.assertAnswer(one.opaqueValue(), QByteArray(b'Hello World'))
    self.assertAnswer(other.opaqueValue(), QByteArray(b''))

  def test_uint_value(self) -> None:
    """What 'uintValue' answers."""
    one, other = self.one, self.other
    #  quint32 QCoapOption::uintValue() const
    self.assertAnswer(one.uintValue(), 1819043144)
    self.assertAnswer(other.uintValue(), 0)

  def test_string_value(self) -> None:
    """What 'stringValue' answers."""
    one, other = self.one, self.other
    #  QString QCoapOption::stringValue() const
    self.assertAnswer(one.stringValue(), 'Hello World')
    self.assertAnswer(other.stringValue(), '')

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QCoapOption::length() const
    self.assertAnswer(one.length(), 11)
    self.assertAnswer(other.length(), 0)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  OptionName QCoapOption::name() const
    self.assertAnswer(one.name(), QCoapOption.OptionName.IfMatch)
    self.assertAnswer(other.name(), QCoapOption.OptionName.Invalid)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCoapOption::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QCoapOption::operator==(const QCoapOption &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QCoapOption(
            QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QCoapOption::operator!=(const QCoapOption &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QCoapOption(
            QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World')),
        True)

  def test_made(self) -> None:
    """What a new QCoapOption answers."""
    one, other = self.one, self.other
    #  QCoapOption::QCoapOption(OptionName name, const QByteArray
    #      &opaqueValue)
    made = QCoapOption(
        QCoapOption.OptionName.IfMatch, QByteArray(b'Hello World'))
    made = QCoapOption(QCoapOption.OptionName.Size1, QByteArray(b'abcdefgh'))
    self.assertAnswer(made.opaqueValue(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.uintValue(), 1684234849)
    self.assertAnswer(made.stringValue(), 'abcdefgh')
    self.assertAnswer(made.length(), 8)
    self.assertAnswer(made.name(), QCoapOption.OptionName.Size1)
    made = QCoapOption()
    self.assertAnswer(made.opaqueValue(), QByteArray(b''))
    self.assertAnswer(made.uintValue(), 0)
    self.assertAnswer(made.stringValue(), '')
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.name(), QCoapOption.OptionName.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QCoapOption(QCoapOption.OptionName.IfMatch)
    self.assertAnswer(made.opaqueValue(), QByteArray(b''))
    self.assertAnswer(made.uintValue(), 0)
    self.assertAnswer(made.stringValue(), '')
    self.assertAnswer(made.length(), 0)
    #  QCoapOption::QCoapOption(OptionName name, const QString &stringValue)
    made = QCoapOption(QCoapOption.OptionName.IfMatch, 'Hello World')
    made = QCoapOption(QCoapOption.OptionName.Size1, 'abcdefgh')
    self.assertAnswer(made.opaqueValue(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.uintValue(), 1684234849)
    self.assertAnswer(made.stringValue(), 'abcdefgh')
    self.assertAnswer(made.length(), 8)
    self.assertAnswer(made.name(), QCoapOption.OptionName.Size1)
    #  QCoapOption::QCoapOption(OptionName name, quint32 intValue)
    made = QCoapOption(QCoapOption.OptionName.IfMatch, 2)
    self.assertAnswer(made.opaqueValue(), QByteArray(b'\x02'))
    self.assertAnswer(made.uintValue(), 2)
    self.assertAnswer(made.stringValue(), '\x02')
    self.assertAnswer(made.length(), 1)
    made = QCoapOption(QCoapOption.OptionName.Size1, 3)
    self.assertAnswer(made.opaqueValue(), QByteArray(b'\x03'))
    self.assertAnswer(made.uintValue(), 3)
    self.assertAnswer(made.stringValue(), '\x03')
    self.assertAnswer(made.length(), 1)
    self.assertAnswer(made.name(), QCoapOption.OptionName.Size1)
    #  QCoapOption::QCoapOption(const QCoapOption &other)
    made = QCoapOption(other)
    self.assertAnswer(made.opaqueValue(), QByteArray(b''))
    self.assertAnswer(made.uintValue(), 0)
    self.assertAnswer(made.stringValue(), '')
    self.assertAnswer(made.length(), 0)
    self.assertAnswer(made.name(), QCoapOption.OptionName.Invalid)
    self.assertAnswer(made.isValid(), False)
    made = QCoapOption(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCoapOption::swap(QCoapOption &other)
    one.swap(other)
    self.assertAnswer(one.opaqueValue(), QByteArray(b''))
    self.assertAnswer(one.uintValue(), 0)
    self.assertAnswer(one.stringValue(), '')
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(one.name(), QCoapOption.OptionName.Invalid)
    self.assertAnswer(one.isValid(), False)
    other.swap(one)
