"""
TestQTextCodec asks each function of QTextCodec what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QChar, QList, QStringConverterBase
from cutienator.QtCore5Compat import QTextCodec

from tests.charon_test import CharonTest


class TestQTextCodec(CharonTest):
  """The functions of QTextCodec."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextCodec.codecForName(b'UTF-8')
    self.other = QTextCodec.codecForName(b'UTF-8')

  def test_codec_for_name(self) -> None:
    """What 'codecForName' answers."""
    #  QTextCodec *QTextCodec::codecForName(const QByteArray &name)
    self.assertIsNone(QTextCodec.codecForName(QByteArray(b'Hello World')))
    self.assertIsNone(QTextCodec.codecForName(QByteArray(b'abcdefgh')))
    #  QTextCodec *QTextCodec::codecForName(const char *name)
    self.assertIsNone(QTextCodec.codecForName('Hello World'))
    self.assertIsNone(QTextCodec.codecForName('abcdefgh'))

  def test_codec_for_mib(self) -> None:
    """What 'codecForMib' answers."""
    #  QTextCodec *QTextCodec::codecForMib(int mib)
    self.assertIsNone(QTextCodec.codecForMib(2))
    self.assertIsNotNone(QTextCodec.codecForMib(3))

  def test_codec_for_locale(self) -> None:
    """What 'codecForLocale' answers."""
    #  QTextCodec *QTextCodec::codecForLocale()
    self.assertIsNotNone(QTextCodec.codecForLocale())

  def test_codec_for_tr(self) -> None:
    """What 'codecForTr' answers."""
    #  QTextCodec *QTextCodec::codecForTr()
    self.assertIsNotNone(QTextCodec.codecForTr())

  def test_codec_for_html(self) -> None:
    """What 'codecForHtml' answers."""
    #  QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba)
    self.assertIsNotNone(QTextCodec.codecForHtml(QByteArray(b'Hello World')))
    self.assertIsNotNone(QTextCodec.codecForHtml(QByteArray(b'abcdefgh')))

  def test_codec_for_utf_text(self) -> None:
    """What 'codecForUtfText' answers."""
    #  QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba)
    self.assertIsNotNone(
        QTextCodec.codecForUtfText(QByteArray(b'Hello World')))
    self.assertIsNotNone(QTextCodec.codecForUtfText(QByteArray(b'abcdefgh')))

  def test_can_encode(self) -> None:
    """What 'canEncode' answers."""
    one, other = self.one, self.other
    #  bool QTextCodec::canEncode(QChar a0) const
    self.assertAnswer(one.canEncode(QChar('l')), True)
    self.assertAnswer(other.canEncode(QChar('b')), True)
    self.assertAnswer(one.canEncode(QChar('=')), True)
    self.assertAnswer(other.canEncode(QChar('l')), True)
    #  bool QTextCodec::canEncode(const QString &a0) const
    self.assertAnswer(one.canEncode('Hello World'), True)
    self.assertAnswer(other.canEncode('abcdefgh'), True)
    self.assertAnswer(one.canEncode('x=1; y=2'), True)
    self.assertAnswer(other.canEncode('Hello World'), True)

  def test_to_unicode(self) -> None:
    """What 'toUnicode' answers."""
    one, other = self.one, self.other
    #  QString QTextCodec::toUnicode(const QByteArray &a0) const
    self.assertAnswer(
        one.toUnicode(QByteArray(b'Hello World')), 'Hello World')
    self.assertAnswer(other.toUnicode(QByteArray(b'abcdefgh')), 'abcdefgh')
    #  QString QTextCodec::toUnicode(const char *chars) const
    self.assertAnswer(one.toUnicode('Hello World'), 'Hello World')
    self.assertAnswer(other.toUnicode('abcdefgh'), 'abcdefgh')

  def test_from_unicode(self) -> None:
    """What 'fromUnicode' answers."""
    one, other = self.one, self.other
    #  QByteArray QTextCodec::fromUnicode(const QString &uc) const
    self.assertAnswer(
        one.fromUnicode('Hello World'), QByteArray(b'Hello World'))
    self.assertAnswer(other.fromUnicode('abcdefgh'), QByteArray(b'abcdefgh'))

  def test_make_decoder(self) -> None:
    """What 'makeDecoder' answers."""
    one, other = self.one, self.other
    #  QTextDecoder *QTextCodec::makeDecoder(ConversionFlags flags) const
    self.assertIsNotNone(
        one.makeDecoder(QStringConverterBase.Flags.Stateless))
    self.assertIsNotNone(
        other.makeDecoder(QStringConverterBase.Flags.UsesIcu))
    self.assertIsNotNone(one.makeDecoder())

  def test_make_encoder(self) -> None:
    """What 'makeEncoder' answers."""
    one, other = self.one, self.other
    #  QTextEncoder *QTextCodec::makeEncoder(ConversionFlags flags) const
    self.assertIsNotNone(
        one.makeEncoder(QStringConverterBase.Flags.Stateless))
    self.assertIsNotNone(
        other.makeEncoder(QStringConverterBase.Flags.UsesIcu))
    self.assertIsNotNone(one.makeEncoder())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QByteArray QTextCodec::name() const
    self.assertAnswer(one.name(), QByteArray(b'UTF-8'))
    self.assertAnswer(other.name(), QByteArray(b'UTF-8'))

  def test_aliases(self) -> None:
    """What 'aliases' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QTextCodec::aliases() const
    self.assertAnswer(one.aliases(), QList[QByteArray]([]))
    self.assertAnswer(other.aliases(), QList[QByteArray]([]))

  def test_mib_enum(self) -> None:
    """What 'mibEnum' answers."""
    one, other = self.one, self.other
    #  int QTextCodec::mibEnum() const
    self.assertAnswer(one.mibEnum(), 106)
    self.assertAnswer(other.mibEnum(), 106)
