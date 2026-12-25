"""
TestQTextCodec asks each function of QTextCodec what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtCore5Compat import QTextCodec

from tests.charon_test import CharonTest


class TestQTextCodec(CharonTest):
  """The functions of QTextCodec."""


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
