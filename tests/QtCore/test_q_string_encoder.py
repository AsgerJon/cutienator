"""
TestQStringEncoder asks each function of QStringEncoder what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringConverter, QStringConverterBase
from cutienator.QtCore import QStringEncoder

from tests.charon_test import CharonTest


class TestQStringEncoder(CharonTest):
  """The functions of QStringEncoder."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringEncoder(
        QStringConverter.Encoding.Utf16,
        QStringConverterBase.Flags.Stateless)
    self.other = QStringEncoder()

  def test_required_space(self) -> None:
    """What 'requiredSpace' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringEncoder::requiredSpace(qsizetype inputLength) const
    self.assertAnswer(one.requiredSpace(2), 6)
    self.assertAnswer(other.requiredSpace(3), 0)

  def test_made(self) -> None:
    """What a new QStringEncoder answers."""
    #  QStringEncoder::QStringEncoder()
    made = QStringEncoder()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    #  QStringEncoder::QStringEncoder(Encoding encoding, Flags flags)
    made = QStringEncoder(
        QStringConverter.Encoding.Utf16,
        QStringConverterBase.Flags.Stateless)
    made = QStringEncoder(
        QStringConverter.Encoding.System, QStringConverterBase.Flags.UsesIcu)
    self.assertAnswer(made.name(), None)
    made = QStringEncoder(QStringConverter.Encoding.Utf16)
    #  QStringEncoder::QStringEncoder(QAnyStringView name, Flags flags)
    made = QStringEncoder(
        'Hello World', QStringConverterBase.Flags.Stateless)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    made = QStringEncoder('abcdefgh', QStringConverterBase.Flags.UsesIcu)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    made = QStringEncoder('Hello World')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
