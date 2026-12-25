"""
TestQRemoteObjectSourceLocationInfo asks each function of
QRemoteObjectSourceLocationInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtRemoteObjects import QRemoteObjectSourceLocationInfo

from tests.charon_test import CharonTest


class TestQRemoteObjectSourceLocationInfo(CharonTest):
  """The functions of QRemoteObjectSourceLocationInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectSourceLocationInfo(
        'Hello World',
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.other = QRemoteObjectSourceLocationInfo()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectSourceLocationInfo::operator==(const
    #      QRemoteObjectSourceLocationInfo &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QRemoteObjectSourceLocationInfo(
            'Hello World',
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectSourceLocationInfo::operator!=(const
    #      QRemoteObjectSourceLocationInfo &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QRemoteObjectSourceLocationInfo(
            'Hello World',
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        True)

  def test_made(self) -> None:
    """What a new QRemoteObjectSourceLocationInfo answers."""
    one, other = self.one, self.other
    #  QRemoteObjectSourceLocationInfo::QRemoteObjectSourceLocationInfo()
    made = QRemoteObjectSourceLocationInfo()
    #  QRemoteObjectSourceLocationInfo::QRemoteObjectSourceLocationInfo(const
    #      QString &typeName_, const QUrl &hostUrl_)
    made = QRemoteObjectSourceLocationInfo(
        'Hello World',
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QRemoteObjectSourceLocationInfo(
        'abcdefgh', QUrl('file:///home/me/notes.txt'))
    #  QRemoteObjectSourceLocationInfo::QRemoteObjectSourceLocationInfo(const
    #      QRemoteObjectSourceLocationInfo &other)
    made = QRemoteObjectSourceLocationInfo(other)
    made = QRemoteObjectSourceLocationInfo(one)
