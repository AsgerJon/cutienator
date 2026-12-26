"""
TestDecodersGo makes objects of the classes Python once never removed, and
sees that the C++ ones go with them, and once each. By hand: Charon asks
what an object answers, and not whether it goes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc

from cutienator.QtCore import QPropertyNotifier, QStringConverter
from cutienator.QtCore import QStringDecoder, QStringEncoder

from worktoy.work_test import BaseTest

UTF8 = QStringConverter.Encoding.Utf8


class TestDecodersGo(BaseTest):
  """The ledger's P381."""

  def test_owned(self) -> None:
    """Python owns what a program makes, however it is made."""
    for one in (QStringDecoder(), QStringDecoder(UTF8),
                QStringDecoder('UTF-16'), QStringEncoder(),
                QStringEncoder(UTF8), QStringEncoder('ISO-8859-1'),
                QStringDecoder.decoderForHtml(b'<p>'),
                QPropertyNotifier()):
      with self.subTest(one=type(one).__name__):
        self.assertTrue(one.uglySide.isOwned())

  def test_many_come_and_go(self) -> None:
    """Each works as long as it is there, one that holds half a letter
    too."""
    for number in range(200):
      with self.subTest(number=number):
        one, other = QStringDecoder(UTF8), QStringEncoder(UTF8)
        self.assertEqual(one.decode(b'h\xc3'), 'h')
        self.assertEqual(one.decode(b'\xb8'), '\xf8')
        self.assertEqual(bytes(other.encode('h\xf8')), b'h\xc3\xb8')
        self.assertFalse(one.hasError() or other.hasError())
        del one, other
    gc.collect()
    self.assertEqual(QStringDecoder(UTF8).decode(b'hay'), 'hay')
