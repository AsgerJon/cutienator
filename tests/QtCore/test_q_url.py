"""
TestQUrl asks each function of QUrl what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtCore import QByteArrayView
from cutienator.QtCore import QList
from cutienator.QtCore import QStringList
from cutienator.QtCore import QUrl
from cutienator.QtCore import QUrlQuery

from tests.charon_test import CharonTest


class TestQUrl(CharonTest):
  """The functions of QUrl."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')
    self.other = QUrl('file:///home/me/notes.txt')
    self.empty = QUrl()

  def test_from_encoded(self) -> None:
    """What 'fromEncoded' answers."""
    #  QUrl QUrl::fromEncoded(QByteArrayView input, ParsingMode mode)
    self.assertAnswer(
        QUrl.fromEncoded(
            QByteArrayView(b'abcdefgh'), QUrl.ParsingMode.DecodedMode),
        QUrl())
    self.assertAnswer(
        QUrl.fromEncoded(QByteArrayView(b'Hello World')),
        QUrl('Hello%20World'))

  def test_from_user_input(self) -> None:
    """What 'fromUserInput' answers."""
    #  QUrl QUrl::fromUserInput(const QString &userInput, const QString
    #      &workingDirectory, UserInputResolutionOptions options)
    self.assertAnswer(QUrl.fromUserInput('Hello World'), QUrl())
    self.assertAnswer(QUrl.fromUserInput('Hello World', 'abcdefgh'), QUrl())

  def test_from_local_file(self) -> None:
    """What 'fromLocalFile' answers."""
    #  QUrl QUrl::fromLocalFile(const QString &localfile)
    self.assertAnswer(
        QUrl.fromLocalFile('Hello World'), QUrl('file:Hello%20World'))
    self.assertAnswer(QUrl.fromLocalFile('abcdefgh'), QUrl('file:abcdefgh'))

  def test_from_percent_encoding(self) -> None:
    """What 'fromPercentEncoding' answers."""
    #  QString QUrl::fromPercentEncoding(const QByteArray &a0)
    self.assertAnswer(
        QUrl.fromPercentEncoding(QByteArray(b'Hello World')), 'Hello World')
    self.assertAnswer(
        QUrl.fromPercentEncoding(QByteArray(b'abcdefgh')), 'abcdefgh')

  def test_to_percent_encoding(self) -> None:
    """What 'toPercentEncoding' answers."""
    #  QByteArray QUrl::toPercentEncoding(const QString &a0, const QByteArray
    #      &exclude, const QByteArray &include)
    self.assertAnswer(
        QUrl.toPercentEncoding(
            'Hello World',
            QByteArray(b'Hello World'),
            QByteArray(b'abcdefgh')),
        QByteArray(b'H%65llo Worl%64'))
    self.assertAnswer(
        QUrl.toPercentEncoding(
            'abcdefgh', QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2')),
        QByteArray(b'abcdefgh'))
    self.assertAnswer(
        QUrl.toPercentEncoding('Hello World'), QByteArray(b'Hello%20World'))
    self.assertAnswer(
        QUrl.toPercentEncoding('Hello World', QByteArray(b'Hello World')),
        QByteArray(b'Hello World'))

  def test_from_ace(self) -> None:
    """What 'fromAce' answers."""
    #  QString QUrl::fromAce(const QByteArray &domain, AceProcessingOptions
    #      options)
    self.assertAnswer(
        QUrl.fromAce(
            QByteArray(b'Hello World'),
            QUrl.AceProcessingOptions.IgnoreIDNWhitelist),
        '')
    self.assertAnswer(
        QUrl.fromAce(
            QByteArray(b'abcdefgh'),
            QUrl.AceProcessingOptions.AceTransitionalProcessing),
        'abcdefgh')
    self.assertAnswer(QUrl.fromAce(QByteArray(b'Hello World')), '')

  def test_to_ace(self) -> None:
    """What 'toAce' answers."""
    #  QByteArray QUrl::toAce(const QString &domain, AceProcessingOptions
    #      options)
    self.assertAnswer(
        QUrl.toAce(
            'Hello World', QUrl.AceProcessingOptions.IgnoreIDNWhitelist),
        QByteArray(b''))
    self.assertAnswer(
        QUrl.toAce(
            'abcdefgh', QUrl.AceProcessingOptions.AceTransitionalProcessing),
        QByteArray(b'abcdefgh'))
    self.assertAnswer(QUrl.toAce('Hello World'), QByteArray(b''))

  def test_idn_whitelist(self) -> None:
    """What 'idnWhitelist' answers."""
    #  QStringList QUrl::idnWhitelist()
    self.assertAnswer(
        QUrl.idnWhitelist(),
        QStringList(
            [
                'ac',
                'ar',
                'asia',
                'at',
                'biz',
                'br',
                'cat',
                'ch',
                'cl',
                'cn',
                'com',
                'de',
                'dk',
                'es',
                'fi',
                'gr',
                'hu',
                'il',
                'info',
                'io',
                'ir',
                'is',
                'jp',
                'kr',
                'li',
                'lt',
                'lu',
                'lv',
                'museum',
                'name',
                'net',
                'no',
                'nu',
                'nz',
                'org',
                'pl',
                'pr',
                'se',
                'sh',
                'tel',
                'th',
                'tm',
                'tw',
                'ua',
                'vn',
                'xn--fiqs8s',
                'xn--fiqz9s',
                'xn--fzc2c9e2c',
                'xn--j6w193g',
                'xn--kprw13d',
                'xn--kpry57d',
                'xn--mgba3a4f16a',
                'xn--mgba3a4fra',
                'xn--mgbaam7a8h',
                'xn--mgbayh7gpa',
                'xn--mgberp4a5d4ar',
                'xn--ogbpf8fl',
                'xn--p1ai',
                'xn--wgbh1c',
                'xn--wgbl6a',
                'xn--xkc2al3hye2a']))

  def test_from_string_list(self) -> None:
    """What 'fromStringList' answers."""
    #  QList<QUrl> QUrl::fromStringList(const QStringList &uris, ParsingMode
    #      mode)
    self.assertAnswer(
        QUrl.fromStringList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
            QUrl.ParsingMode.StrictMode),
        QList[QUrl](
            [
                QUrl('a'),
                QUrl('bc'),
                QUrl('def'),
                QUrl('gh'),
                QUrl('i'),
                QUrl('jk'),
                QUrl('lmn'),
                QUrl('op')]))
    self.assertAnswer(
        QUrl.fromStringList(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
            QUrl.ParsingMode.DecodedMode),
        QList[QUrl](
            [
                QUrl(),
                QUrl(),
                QUrl(),
                QUrl(),
                QUrl(),
                QUrl(),
                QUrl(),
                QUrl()]))
    self.assertAnswer(
        QUrl.fromStringList(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        QList[QUrl](
            [
                QUrl('a'),
                QUrl('bc'),
                QUrl('def'),
                QUrl('gh'),
                QUrl('i'),
                QUrl('jk'),
                QUrl('lmn'),
                QUrl('op')]))

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QUrl::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')
    self.assertAnswer(empty.errorString(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_scheme(self) -> None:
    """What 'scheme' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QUrl::scheme() const
    self.assertAnswer(one.scheme(), 'https')
    self.assertAnswer(other.scheme(), 'file')
    self.assertAnswer(empty.scheme(), '')

  def test_authority(self) -> None:
    """What 'authority' answers."""
    one, other = self.one, self.other
    #  QString QUrl::authority(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.authority(QUrl.ComponentFormattingOptions.EncodeSpaces),
        'me:pw@example.org:8080')
    self.assertAnswer(
        other.authority(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.authority(), 'me:pw@example.org:8080')

  def test_user_info(self) -> None:
    """What 'userInfo' answers."""
    one, other = self.one, self.other
    #  QString QUrl::userInfo(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.userInfo(QUrl.ComponentFormattingOptions.EncodeSpaces), 'me:pw')
    self.assertAnswer(
        other.userInfo(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.userInfo(), 'me:pw')

  def test_user_name(self) -> None:
    """What 'userName' answers."""
    one, other = self.one, self.other
    #  QString QUrl::userName(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.userName(QUrl.ComponentFormattingOptions.EncodeSpaces), 'me')
    self.assertAnswer(
        other.userName(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.userName(), 'me')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QUrl::password(ComponentFormattingOptions a0) const
    self.assertAnswer(
        one.password(QUrl.ComponentFormattingOptions.EncodeSpaces), 'pw')
    self.assertAnswer(
        other.password(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.password(), 'pw')

  def test_host(self) -> None:
    """What 'host' answers."""
    one, other = self.one, self.other
    #  QString QUrl::host(ComponentFormattingOptions a0) const
    self.assertAnswer(
        one.host(QUrl.ComponentFormattingOptions.EncodeSpaces),
        'example.org')
    self.assertAnswer(
        other.host(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.host(), 'example.org')

  def test_port(self) -> None:
    """What 'port' answers."""
    one, other = self.one, self.other
    #  int QUrl::port(int defaultPort) const
    self.assertAnswer(one.port(2), 8080)
    self.assertAnswer(other.port(3), 3)
    self.assertAnswer(one.port(), 8080)

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QUrl::path(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.path(QUrl.ComponentFormattingOptions.EncodeSpaces), '/a/b.txt')
    self.assertAnswer(
        other.path(QUrl.ComponentFormattingOptions.FullyDecoded),
        '/home/me/notes.txt')
    self.assertAnswer(one.path(), '/a/b.txt')

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QUrl::fileName(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.fileName(QUrl.ComponentFormattingOptions.EncodeSpaces), 'b.txt')
    self.assertAnswer(
        other.fileName(QUrl.ComponentFormattingOptions.FullyDecoded),
        'notes.txt')
    self.assertAnswer(one.fileName(), 'b.txt')

  def test_has_query(self) -> None:
    """What 'hasQuery' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::hasQuery() const
    self.assertAnswer(one.hasQuery(), True)
    self.assertAnswer(other.hasQuery(), False)
    self.assertAnswer(empty.hasQuery(), False)

  def test_query(self) -> None:
    """What 'query' answers."""
    one, other = self.one, self.other
    #  QString QUrl::query(ComponentFormattingOptions a0) const
    self.assertAnswer(
        one.query(QUrl.ComponentFormattingOptions.EncodeSpaces), 'x=1&y=2')
    self.assertAnswer(
        other.query(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.query(), 'x=1&y=2')

  def test_has_fragment(self) -> None:
    """What 'hasFragment' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::hasFragment() const
    self.assertAnswer(one.hasFragment(), True)
    self.assertAnswer(other.hasFragment(), False)
    self.assertAnswer(empty.hasFragment(), False)

  def test_fragment(self) -> None:
    """What 'fragment' answers."""
    one, other = self.one, self.other
    #  QString QUrl::fragment(ComponentFormattingOptions options) const
    self.assertAnswer(
        one.fragment(QUrl.ComponentFormattingOptions.EncodeSpaces), 'top')
    self.assertAnswer(
        other.fragment(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.fragment(), 'top')

  def test_resolved(self) -> None:
    """What 'resolved' answers."""
    one, other = self.one, self.other
    #  QUrl QUrl::resolved(const QUrl &relative) const
    self.assertAnswer(one.resolved(other), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.resolved(one),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_is_relative(self) -> None:
    """What 'isRelative' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::isRelative() const
    self.assertAnswer(one.isRelative(), False)
    self.assertAnswer(other.isRelative(), False)
    self.assertAnswer(empty.isRelative(), True)

  def test_is_parent_of(self) -> None:
    """What 'isParentOf' answers."""
    one, other = self.one, self.other
    #  bool QUrl::isParentOf(const QUrl &url) const
    self.assertAnswer(one.isParentOf(other), False)
    self.assertAnswer(other.isParentOf(one), False)
    self.assertAnswer(one.isParentOf(one), False)
    self.assertAnswer(
        other.isParentOf(QUrl('file:///home/me/notes.txt')), False)

  def test_is_local_file(self) -> None:
    """What 'isLocalFile' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::isLocalFile() const
    self.assertAnswer(one.isLocalFile(), False)
    self.assertAnswer(other.isLocalFile(), True)
    self.assertAnswer(empty.isLocalFile(), False)

  def test_to_local_file(self) -> None:
    """What 'toLocalFile' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QUrl::toLocalFile() const
    self.assertAnswer(one.toLocalFile(), '')
    self.assertAnswer(other.toLocalFile(), '/home/me/notes.txt')
    self.assertAnswer(empty.toLocalFile(), '')

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QUrl::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), True)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QUrl::setUrl(const QString &url, ParsingMode mode)
    one.setUrl('Hello World', QUrl.ParsingMode.StrictMode)
    other.setUrl('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))
    one.setUrl('Hello World')
    self.assertAnswer(one, QUrl('Hello%20World'))

  def test_set_scheme(self) -> None:
    """What 'setScheme' answers."""
    one, other = self.one, self.other
    #  void QUrl::setScheme(const QString &scheme)
    one.setScheme('Hello World')
    other.setScheme('abcdefgh')
    self.assertAnswer(other, QUrl('abcdefgh:///home/me/notes.txt'))

  def test_set_authority(self) -> None:
    """What 'setAuthority' answers."""
    one, other = self.one, self.other
    #  void QUrl::setAuthority(const QString &authority, ParsingMode mode)
    one.setAuthority('Hello World', QUrl.ParsingMode.StrictMode)
    other.setAuthority('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))
    one.setAuthority('Hello World')

  def test_set_user_info(self) -> None:
    """What 'setUserInfo' answers."""
    one, other = self.one, self.other
    #  void QUrl::setUserInfo(const QString &userInfo, ParsingMode mode)
    one.setUserInfo('Hello World', QUrl.ParsingMode.StrictMode)
    other.setUserInfo('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))
    one.setUserInfo('Hello World')
    self.assertAnswer(
        one,
        QUrl('https://Hello%20World@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_set_user_name(self) -> None:
    """What 'setUserName' answers."""
    one, other = self.one, self.other
    #  void QUrl::setUserName(const QString &userName, ParsingMode mode)
    one.setUserName('Hello World', QUrl.ParsingMode.StrictMode)
    other.setUserName('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file://abcdefgh@/home/me/notes.txt'))
    one.setUserName('Hello World')
    self.assertAnswer(
        one,
        QUrl(
            'https://Hello%20World:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QUrl::setPassword(const QString &password, ParsingMode mode)
    one.setPassword('Hello World', QUrl.ParsingMode.StrictMode)
    other.setPassword('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file://:abcdefgh@/home/me/notes.txt'))
    one.setPassword('Hello World')
    self.assertAnswer(
        one,
        QUrl(
            'https://me:Hello%20World@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_set_host(self) -> None:
    """What 'setHost' answers."""
    one, other = self.one, self.other
    #  void QUrl::setHost(const QString &host, ParsingMode mode)
    one.setHost('Hello World', QUrl.ParsingMode.StrictMode)
    other.setHost('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file://abcdefgh/home/me/notes.txt'))
    one.setHost('Hello World')

  def test_set_port(self) -> None:
    """What 'setPort' answers."""
    one, other = self.one, self.other
    #  void QUrl::setPort(int port)
    one.setPort(2)
    self.assertAnswer(
        one, QUrl('https://me:pw@example.org:2/a/b.txt?x=1&y=2#top'))
    other.setPort(3)
    self.assertAnswer(other, QUrl('file://:3/home/me/notes.txt'))

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QUrl::setPath(const QString &path, ParsingMode mode)
    one.setPath('Hello World', QUrl.ParsingMode.StrictMode)
    other.setPath('abcdefgh', QUrl.ParsingMode.DecodedMode)
    one.setPath('Hello World')

  def test_set_query(self) -> None:
    """What 'setQuery' answers."""
    one, other = self.one, self.other
    #  void QUrl::setQuery(const QString &query, ParsingMode mode)
    one.setQuery('Hello World', QUrl.ParsingMode.StrictMode)
    other.setQuery('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt?abcdefgh'))
    one.setQuery('Hello World')
    self.assertAnswer(
        one,
        QUrl('https://me:pw@example.org:8080/a/b.txt?Hello%20World#top'))
    #  void QUrl::setQuery(const QUrlQuery &query)
    one.setQuery(QUrlQuery('a=1&b=2&abcdefgh=x'))
    self.assertAnswer(
        one,
        QUrl(
            'https://me:pw@example.org:8080/a/b.txt?a=1&b=2&abcdefgh=x#top'))
    other.setQuery(QUrlQuery('b=5'))
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt?b=5'))

  def test_set_fragment(self) -> None:
    """What 'setFragment' answers."""
    one, other = self.one, self.other
    #  void QUrl::setFragment(const QString &fragment, ParsingMode mode)
    one.setFragment('Hello World', QUrl.ParsingMode.StrictMode)
    other.setFragment('abcdefgh', QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt#abcdefgh'))
    one.setFragment('Hello World')
    self.assertAnswer(
        one,
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#Hello%20World'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QUrl('file:///home/me/notes.txt'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QUrl('file:///home/me/notes.txt'), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QUrl('file:///home/me/notes.txt'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QUrl('file:///home/me/notes.txt'), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QUrl('file:///home/me/notes.txt'), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QUrl &lhs, const QUrl &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QUrl('file:///home/me/notes.txt'), True)

  def test_made(self) -> None:
    """What a new QUrl answers."""
    #  QUrl::QUrl()
    self.assertAnswer(QUrl(), QUrl())
    #  QUrl::QUrl(const QUrl &copy)
    self.assertAnswer(
        QUrl(QUrl('file:///home/me/notes.txt')),
        QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        QUrl(QUrl('http://example.com/')), QUrl('http://example.com/'))
    #  QUrl::QUrl(const QString &url, ParsingMode mode)
    self.assertAnswer(QUrl('abcdefgh', QUrl.ParsingMode.DecodedMode), QUrl())
    self.assertAnswer(QUrl('Hello World'), QUrl('Hello%20World'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QUrl::swap(QUrl &other)
    other = QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')
    one.swap(other)
    self.assertAnswer(
        one, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other = QUrl('file:///home/me/notes.txt')
    other.swap(other)
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QUrl::clear()
    one.clear()
    self.assertAnswer(one, QUrl())
    other.clear()
    self.assertAnswer(other, QUrl())
    empty.clear()
    self.assertAnswer(empty, QUrl())

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QUrl::detach()
    one.detach()
    self.assertAnswer(
        one, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.detach()
    self.assertAnswer(other, QUrl('file:///home/me/notes.txt'))
    empty.detach()
    self.assertAnswer(empty, QUrl())
