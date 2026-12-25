"""
TestQStringDecoder asks each function of QStringDecoder what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArrayView, QStringConverter
from cutienator.QtCore import QStringConverterBase, QStringDecoder

from tests.charon_test import CharonTest


class TestQStringDecoder(CharonTest):
  """The functions of QStringDecoder."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringDecoder(
        QStringConverter.Encoding.Utf16,
        QStringConverterBase.Flags.Stateless)
    self.other = QStringDecoder()

  def test_required_space(self) -> None:
    """What 'requiredSpace' answers."""
    one, other = self.one, self.other
    #  qsizetype QStringDecoder::requiredSpace(qsizetype inputLength) const
    self.assertAnswer(one.requiredSpace(2), 3)
    self.assertAnswer(other.requiredSpace(3), 0)

  def test_made(self) -> None:
    """What a new QStringDecoder answers."""
    #  QStringDecoder::QStringDecoder(Encoding encoding, Flags flags)
    made = QStringDecoder(
        QStringConverter.Encoding.Utf16,
        QStringConverterBase.Flags.Stateless)
    made = QStringDecoder(
        QStringConverter.Encoding.System, QStringConverterBase.Flags.UsesIcu)
    self.assertAnswer(made.name(), None)
    made = QStringDecoder(QStringConverter.Encoding.Utf16)
    #  QStringDecoder::QStringDecoder()
    made = QStringDecoder()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    #  QStringDecoder::QStringDecoder(QAnyStringView name, Flags f)
    made = QStringDecoder(
        'Hello World', QStringConverterBase.Flags.Stateless)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    made = QStringDecoder('abcdefgh', QStringConverterBase.Flags.UsesIcu)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)
    made = QStringDecoder('Hello World')
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.name(), None)

  def test_decoder_for_html(self) -> None:
    """What 'decoderForHtml' answers."""
    #  QStringDecoder QStringDecoder::decoderForHtml(QByteArrayView data)
    given = QStringDecoder.decoderForHtml(QByteArrayView(b'Hello World'))
    self.assertIs(type(given), QStringDecoder)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.name(), 'UTF-8')
    given = QStringDecoder.decoderForHtml(QByteArrayView(b'abcdefgh'))
    self.assertIs(type(given), QStringDecoder)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.name(), 'UTF-8')
