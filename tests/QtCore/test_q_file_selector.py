"""
TestQFileSelector asks each function of QFileSelector what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFileSelector, QObject, QStringList, QUrl

from tests.charon_test import CharonTest


class TestQFileSelector(CharonTest):
  """The functions of QFileSelector."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileSelector()
    self.other = QFileSelector()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFileSelector::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QFileSelector.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QFileSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFileSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFileSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFileSelector::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_select(self) -> None:
    """What 'select' answers."""
    one, other = self.one, self.other
    #  QString QFileSelector::select(const QString &filePath) const
    self.assertAnswer(one.select('Hello World'), 'Hello World')
    self.assertAnswer(other.select('abcdefgh'), 'abcdefgh')
    #  QUrl QFileSelector::select(const QUrl &filePath) const
    self.assertAnswer(
        one.select(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.select(QUrl('file:///home/me/notes.txt')),
        QUrl('file:///home/me/notes.txt'))

  def test_extra_selectors(self) -> None:
    """What 'extraSelectors' answers."""
    one, other = self.one, self.other
    #  QStringList QFileSelector::extraSelectors() const
    self.assertAnswer(one.extraSelectors(), QStringList([]))
    self.assertAnswer(other.extraSelectors(), QStringList([]))

  def test_set_extra_selectors(self) -> None:
    """What 'setExtraSelectors' answers."""
    one, other = self.one, self.other
    #  void QFileSelector::setExtraSelectors(const QStringList &list)
    one.setExtraSelectors(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.extraSelectors(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setExtraSelectors(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.extraSelectors(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QFileSelector answers."""
    #  QFileSelector::QFileSelector(QObject *parent)
    parent = QObject()
    made = QFileSelector(parent)
    parent2 = QObject()
    made = QFileSelector(parent2)
    made = QFileSelector()
