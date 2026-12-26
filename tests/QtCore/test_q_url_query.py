"""
TestQUrlQuery asks each function of QUrlQuery what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar, QStringList, QUrl, QUrlQuery

from tests.charon_test import CharonTest


class TestQUrlQuery(CharonTest):
  """The functions of QUrlQuery."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUrlQuery('a=1&b=2&abcdefgh=x')
    self.other = QUrlQuery('b=5')

  def test_default_query_value_delimiter(self) -> None:
    """What 'defaultQueryValueDelimiter' answers."""
    #  char16_t QUrlQuery::defaultQueryValueDelimiter()
    self.assertAnswer(QUrlQuery.defaultQueryValueDelimiter(), 61)

  def test_default_query_pair_delimiter(self) -> None:
    """What 'defaultQueryPairDelimiter' answers."""
    #  char16_t QUrlQuery::defaultQueryPairDelimiter()
    self.assertAnswer(QUrlQuery.defaultQueryPairDelimiter(), 38)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QUrlQuery::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other = self.one, self.other
    #  bool QUrlQuery::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)

  def test_query(self) -> None:
    """What 'query' answers."""
    one, other = self.one, self.other
    #  QString QUrlQuery::query(QUrl::ComponentFormattingOptions encoding)
    #      const
    self.assertAnswer(
        one.query(QUrl.ComponentFormattingOptions.EncodeSpaces),
        'a=1&b=2&abcdefgh=x')
    self.assertAnswer(
        other.query(QUrl.ComponentFormattingOptions.FullyDecoded), 'b=5')
    self.assertAnswer(one.query(), 'a=1&b=2&abcdefgh=x')

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QUrlQuery::toString(QUrl::ComponentFormattingOptions encoding)
    #      const
    self.assertAnswer(
        one.toString(QUrl.ComponentFormattingOptions.EncodeSpaces),
        'a=1&b=2&abcdefgh=x')
    self.assertAnswer(
        other.toString(QUrl.ComponentFormattingOptions.FullyDecoded), 'b=5')
    self.assertAnswer(one.toString(), 'a=1&b=2&abcdefgh=x')

  def test_query_value_delimiter(self) -> None:
    """What 'queryValueDelimiter' answers."""
    one, other = self.one, self.other
    #  QChar QUrlQuery::queryValueDelimiter() const
    self.assertAnswer(one.queryValueDelimiter(), QChar('='))
    self.assertAnswer(other.queryValueDelimiter(), QChar('='))

  def test_query_pair_delimiter(self) -> None:
    """What 'queryPairDelimiter' answers."""
    one, other = self.one, self.other
    #  QChar QUrlQuery::queryPairDelimiter() const
    self.assertAnswer(one.queryPairDelimiter(), QChar('&'))
    self.assertAnswer(other.queryPairDelimiter(), QChar('&'))

  def test_has_query_item(self) -> None:
    """What 'hasQueryItem' answers."""
    one, other = self.one, self.other
    #  bool QUrlQuery::hasQueryItem(const QString &key) const
    self.assertAnswer(one.hasQueryItem('Hello World'), False)
    self.assertAnswer(other.hasQueryItem('abcdefgh'), False)
    self.assertAnswer(one.hasQueryItem('x=1; y=2'), False)
    self.assertAnswer(other.hasQueryItem('Hello World'), False)

  def test_query_item_value(self) -> None:
    """What 'queryItemValue' answers."""
    one, other = self.one, self.other
    #  QString QUrlQuery::queryItemValue(const QString &key,
    #      QUrl::ComponentFormattingOptions encoding) const
    self.assertAnswer(
        one.queryItemValue(
            'Hello World', QUrl.ComponentFormattingOptions.EncodeSpaces),
        '')
    self.assertAnswer(
        other.queryItemValue(
            'abcdefgh', QUrl.ComponentFormattingOptions.FullyDecoded),
        '')
    self.assertAnswer(one.queryItemValue('Hello World'), '')

  def test_all_query_item_values(self) -> None:
    """What 'allQueryItemValues' answers."""
    one, other = self.one, self.other
    #  QStringList QUrlQuery::allQueryItemValues(const QString &key,
    #      QUrl::ComponentFormattingOptions encoding) const
    self.assertAnswer(
        one.allQueryItemValues(
            'Hello World', QUrl.ComponentFormattingOptions.EncodeSpaces),
        QStringList([]))
    self.assertAnswer(
        other.allQueryItemValues(
            'abcdefgh', QUrl.ComponentFormattingOptions.FullyDecoded),
        QStringList([]))
    self.assertAnswer(one.allQueryItemValues('Hello World'), QStringList([]))

  def test_set_query(self) -> None:
    """What 'setQuery' answers."""
    one, other = self.one, self.other
    #  void QUrlQuery::setQuery(const QString &queryString)
    one.setQuery('Hello World')
    other.setQuery('abcdefgh')

  def test_set_query_delimiters(self) -> None:
    """What 'setQueryDelimiters' answers."""
    one, other = self.one, self.other
    #  void QUrlQuery::setQueryDelimiters(QChar valueDelimiter, QChar
    #      pairDelimiter)
    one.setQueryDelimiters(QChar('l'), QChar('b'))
    self.assertAnswer(one.queryValueDelimiter(), QChar('l'))
    self.assertAnswer(one.queryPairDelimiter(), QChar('b'))
    other.setQueryDelimiters(QChar('b'), QChar('='))
    self.assertAnswer(other.queryValueDelimiter(), QChar('b'))
    self.assertAnswer(other.queryPairDelimiter(), QChar('='))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QUrlQuery &lhs, const QUrlQuery &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QUrlQuery('a=1&b=2&abcdefgh=x'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QUrlQuery &lhs, const QUrlQuery &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QUrlQuery('a=1&b=2&abcdefgh=x'), True)

  def test_made(self) -> None:
    """What a new QUrlQuery answers."""
    one, other = self.one, self.other
    #  QUrlQuery::QUrlQuery()
    made = QUrlQuery()
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.isDetached(), False)
    #  QUrlQuery::QUrlQuery(const QUrl &url)
    made = QUrlQuery(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QUrlQuery(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(made.isEmpty(), True)
    self.assertAnswer(made.isDetached(), False)
    #  QUrlQuery::QUrlQuery(const QString &queryString)
    made = QUrlQuery('Hello World')
    made = QUrlQuery('abcdefgh')
    #  QUrlQuery::QUrlQuery(const QUrlQuery &other)
    made = QUrlQuery(other)
    self.assertAnswer(made.isDetached(), False)
    made = QUrlQuery(one)
    self.assertAnswer(made.isDetached(), False)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QUrlQuery::swap(QUrlQuery &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QUrlQuery::clear()
    one.clear()
    self.assertAnswer(one.isEmpty(), True)
    other.clear()
    self.assertAnswer(other.isEmpty(), True)

  def test_add_query_item(self) -> None:
    """What 'addQueryItem' answers."""
    one, other = self.one, self.other
    #  void QUrlQuery::addQueryItem(const QString &key, const QString &value)
    one.addQueryItem('Hello World', 'abcdefgh')
    other.addQueryItem('abcdefgh', 'x=1; y=2')

  def test_query_items(self) -> None:
    """What 'queryItems' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<QString, QString>>
    #      QUrlQuery::queryItems(QUrl::ComponentFormattingOptions encoding)
    #      const
    self.assertAnswer(
        one.queryItems(QUrl.ComponentFormattingOptions.EncodeSpaces),
        [('a', '1'), ('b', '2'), ('abcdefgh', 'x')])
    self.assertAnswer(
        other.queryItems(QUrl.ComponentFormattingOptions.FullyDecoded),
        [('b', '5')])
    self.assertAnswer(
        one.queryItems(), [('a', '1'), ('b', '2'), ('abcdefgh', 'x')])
