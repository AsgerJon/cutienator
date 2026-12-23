"""
TestLedgerP97Plus tests '+' of a QByteArray and of a QString, the ledger's
P97, written by hand on 2026-12-15 on his word "add the __add__": Qt's own
line, a copy with '+=' of the other. They run against the real target file.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest


class TestLedgerP97Plus(BaseTest):
  """Two of them in one."""

  def test_two_byte_arrays(self) -> None:
    """A new QByteArray of both, each side as it was."""
    from cutienator.QtCore import QByteArray, QByteArrayView
    array = QByteArray(b'a\0')
    for other in (QByteArray(b'bc'), b'bc', bytearray(b'bc'),
                  memoryview(b'bc'), QByteArrayView(b'bc'), 'bc'):
      with self.subTest(other=type(other).__name__):
        for made, wanted in ((array + other, b'a\0bc'),
                             (other + array, b'bca\0')):
          self.assertIs(type(made), QByteArray)
          self.assertEqual(bytes(made), wanted)
    self.assertEqual(bytes(array), b'a\0')
    self.assertEqual(bytes(array + array), b'a\0a\0')
    self.assertEqual(bytes(array + b'' + 'b' + b'c'), b'a\0bc')
    made = array + b'b'
    made += b'c'
    self.assertEqual(bytes(array), b'a\0')

  def test_a_letter_is_one_byte(self) -> None:
    """As '+=' takes it, so that what 'at' gives goes back in as it was;
    longer text is UTF-8."""
    from cutienator.QtCore import QByteArray
    array = QByteArray(b'\xe6')
    self.assertEqual(bytes(array + array.at(0)), b'\xe6\xe6')
    self.assertEqual(bytes(array.at(0) + array), b'\xe6\xe6')
    self.assertEqual(
      bytes(QByteArray() + 'b%s' % chr(0xE6)), b'b\xc3\xa6')

  def test_two_texts(self) -> None:
    """A new QString of both, as '+=' leaves one, each side as it was."""
    from cutienator.QtCore import QByteArray, QChar, QLatin1String, QString
    from cutienator.QtCore import QStringView
    text = QString('a')
    for other in ('b', QString('b'), QChar(98, 0), QLatin1String('b'),
                  QStringView('b'), QByteArray(b'b'), b'b'):
      with self.subTest(other=type(other).__name__):
        for made, wanted in ((text + other, 'ab'), (other + text, 'ba')):
          self.assertIs(type(made), QString)
          self.assertEqual(str(made), wanted)
        grown = QString('a')
        held = grown
        grown += other
        self.assertIs(grown, held)
        self.assertEqual(str(grown), 'ab')
    self.assertEqual(str(text), 'a')
    self.assertEqual(str(text + text + 'c'), 'aac')

  def test_every_letter_goes_across(self) -> None:
    """One of two units of UTF-16, half of such a pair, and UTF-8 bytes."""
    from cutienator.QtCore import QByteArray, QChar, QString
    smile, ae = chr(0x1F600), chr(0xE6)
    self.assertEqual(str(QString(smile) + QString(ae)), smile + ae)
    self.assertEqual(str(QString('a') + QByteArray(ae.encode())), 'a' + ae)
    half = QString('a')
    half += QChar(0x3D, 0xD8)
    made = QString('b') + half
    self.assertEqual(
      [made.at(place).unicode() for place in range(made.size())],
      [98, 97, 0xD83D])

  def test_what_is_no_text_is_refused(self) -> None:
    """With Python's own TypeError. A number on the right of a QByteArray is
    one 'char' since 2026-12-22 (the ledger's P216)."""
    from cutienator.QtCore import QByteArray, QByteArrayView, QString, QUrl
    for one, others in ((QByteArray(b'a'), (None, QUrl('b'), ['b'])),
                        (QString('a'), (None, 3, QUrl('b'), ['b']))):
      for other in others:
        with self.assertRaises(TypeError):
          one + other
        with self.assertRaises(TypeError):
          other + one
    with self.assertRaises(TypeError):
      3 + QByteArray(b'a')
    with self.assertRaises(TypeError):
      QString('a') + QByteArrayView(b'b')
