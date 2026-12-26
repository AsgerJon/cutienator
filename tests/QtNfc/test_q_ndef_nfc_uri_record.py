"""
TestQNdefNfcUriRecord asks each function of QNdefNfcUriRecord what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtNfc import QNdefNfcUriRecord, QNdefRecord

from tests.charon_test import CharonTest


class TestQNdefNfcUriRecord(CharonTest):
  """The functions of QNdefNfcUriRecord."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNdefNfcUriRecord()
    self.other = QNdefNfcUriRecord()

  def test_uri(self) -> None:
    """What 'uri' answers."""
    one, other = self.one, self.other
    #  QUrl QNdefNfcUriRecord::uri() const
    self.assertAnswer(one.uri(), QUrl())
    self.assertAnswer(other.uri(), QUrl())

  def test_set_uri(self) -> None:
    """What 'setUri' answers."""
    one, other = self.one, self.other
    #  void QNdefNfcUriRecord::setUri(const QUrl &uri)
    one.setUri(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.uri(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.payload(),
        QByteArray(b'\x04me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.isEmpty(), False)
    other.setUri(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.uri(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.payload(), QByteArray(b'\x1d/home/me/notes.txt'))
    self.assertAnswer(other.isEmpty(), False)

  def test_made(self) -> None:
    """What a new QNdefNfcUriRecord answers."""
    one, other = self.one, self.other
    #  QNdefNfcUriRecord::QNdefNfcUriRecord()
    made = QNdefNfcUriRecord()
    #  QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefNfcUriRecord &other)
    made = QNdefNfcUriRecord(other)
    made = QNdefNfcUriRecord(one)
    #  QNdefNfcUriRecord::QNdefNfcUriRecord(const QNdefRecord &other)
    made = QNdefNfcUriRecord(
        QNdefRecord(
            QNdefRecord.TypeNameFormat.NfcRtd, QByteArray(b'Hello World')))
