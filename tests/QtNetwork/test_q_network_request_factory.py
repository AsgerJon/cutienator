"""
TestQNetworkRequestFactory asks each function of QNetworkRequestFactory what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QUrl, QUrlQuery, QVariant
from cutienator.QtNetwork import QHttpHeaders, QNetworkRequest
from cutienator.QtNetwork import QNetworkRequestFactory, QSslConfiguration

from tests.charon_test import CharonTest


class TestQNetworkRequestFactory(CharonTest):
  """The functions of QNetworkRequestFactory."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkRequestFactory(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.other = QNetworkRequestFactory()

  def test_base_url(self) -> None:
    """What 'baseUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QNetworkRequestFactory::baseUrl() const
    self.assertAnswer(
        one.baseUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(other.baseUrl(), QUrl())

  def test_ssl_configuration(self) -> None:
    """What 'sslConfiguration' answers."""
    one, other = self.one, self.other
    #  QSslConfiguration QNetworkRequestFactory::sslConfiguration() const
    given = one.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)
    given = other.sslConfiguration()
    self.assertIs(type(given), QSslConfiguration)

  def test_create_request(self) -> None:
    """What 'createRequest' answers."""
    one, other = self.one, self.other
    #  QNetworkRequest QNetworkRequestFactory::createRequest() const
    given = one.createRequest()
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(
        given.url(), QUrl('https://example.org:8080/a/b.txt?x=1&y=2#top'))
    given = other.createRequest()
    self.assertIs(type(given), QNetworkRequest)
    #  QNetworkRequest QNetworkRequestFactory::createRequest(const QUrlQuery
    #      &query) const
    given = one.createRequest(QUrlQuery('a=1&b=2&abcdefgh=x'))
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(
        given.url(),
        QUrl('https://example.org:8080/a/b.txt?a=1&b=2&abcdefgh=x#top'))
    given = other.createRequest(QUrlQuery('b=5'))
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(given.url(), QUrl('?b=5'))
    #  QNetworkRequest QNetworkRequestFactory::createRequest(const QString
    #      &path) const
    given = one.createRequest('Hello World')
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(
        given.url(),
        QUrl('https://example.org:8080/a/b.txt/Hello%20World?x=1&y=2#top'))
    given = other.createRequest('abcdefgh')
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(given.url(), QUrl('/abcdefgh'))
    #  QNetworkRequest QNetworkRequestFactory::createRequest(const QString
    #      &path, const QUrlQuery &query) const
    given = one.createRequest('Hello World', QUrlQuery('a=1&b=2&abcdefgh=x'))
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(
        given.url(),
        QUrl(
            'https://example.org:8080/a/b.txt/Hello%20World?a=1&b=2&abcdef'
            'gh=x#top'))
    given = other.createRequest('abcdefgh', QUrlQuery('b=5'))
    self.assertIs(type(given), QNetworkRequest)
    self.assertAnswer(given.url(), QUrl('/abcdefgh?b=5'))

  def test_common_headers(self) -> None:
    """What 'commonHeaders' answers."""
    one, other = self.one, self.other
    #  QHttpHeaders QNetworkRequestFactory::commonHeaders() const
    given = one.commonHeaders()
    self.assertIs(type(given), QHttpHeaders)
    given = other.commonHeaders()
    self.assertIs(type(given), QHttpHeaders)

  def test_bearer_token(self) -> None:
    """What 'bearerToken' answers."""
    one, other = self.one, self.other
    #  QByteArray QNetworkRequestFactory::bearerToken() const
    self.assertAnswer(one.bearerToken(), QByteArray(b''))
    self.assertAnswer(other.bearerToken(), QByteArray(b''))

  def test_user_name(self) -> None:
    """What 'userName' answers."""
    one, other = self.one, self.other
    #  QString QNetworkRequestFactory::userName() const
    self.assertAnswer(one.userName(), '')
    self.assertAnswer(other.userName(), '')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QNetworkRequestFactory::password() const
    self.assertAnswer(one.password(), '')
    self.assertAnswer(other.password(), '')

  def test_transfer_timeout(self) -> None:
    """What 'transferTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QNetworkRequestFactory::transferTimeout()
    #      const
    self.assertAnswer(one.transferTimeout(), 0)
    self.assertAnswer(other.transferTimeout(), 0)

  def test_query_parameters(self) -> None:
    """What 'queryParameters' answers."""
    one, other = self.one, self.other
    #  QUrlQuery QNetworkRequestFactory::queryParameters() const
    self.assertAnswer(one.queryParameters(), QUrlQuery())
    self.assertAnswer(other.queryParameters(), QUrlQuery())

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  QNetworkRequest::Priority QNetworkRequestFactory::priority() const
    self.assertAnswer(
        one.priority(), QNetworkRequest.Priority.NormalPriority)
    self.assertAnswer(
        other.priority(), QNetworkRequest.Priority.NormalPriority)

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  QVariant QNetworkRequestFactory::attribute(QNetworkRequest::Attribute
    #      attribute) const
    self.assertAnswer(
        one.attribute(QNetworkRequest.Attribute.HttpReasonPhraseAttribute),
        QVariant())
    self.assertAnswer(
        other.attribute(QNetworkRequest.Attribute.UserMax), QVariant())
    #  QVariant QNetworkRequestFactory::attribute(QNetworkRequest::Attribute
    #      attribute, const QVariant &defaultValue) const
    self.assertAnswer(
        one.attribute(
            QNetworkRequest.Attribute.HttpReasonPhraseAttribute,
            QVariant(5)),
        QVariant(5))
    self.assertAnswer(
        other.attribute(QNetworkRequest.Attribute.UserMax, QVariant('12')),
        QVariant('12'))

  def test_set_base_url(self) -> None:
    """What 'setBaseUrl' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setBaseUrl(const QUrl &url)
    one.setBaseUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setBaseUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.baseUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_ssl_configuration(self) -> None:
    """What 'setSslConfiguration' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setSslConfiguration(const
    #      QSslConfiguration &configuration)
    one.setSslConfiguration(QSslConfiguration())
    other.setSslConfiguration(QSslConfiguration())

  def test_set_common_headers(self) -> None:
    """What 'setCommonHeaders' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setCommonHeaders(const QHttpHeaders
    #      &headers)
    one.setCommonHeaders(QHttpHeaders())
    other.setCommonHeaders(QHttpHeaders())

  def test_set_bearer_token(self) -> None:
    """What 'setBearerToken' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setBearerToken(const QByteArray &token)
    one.setBearerToken(QByteArray(b'Hello World'))
    self.assertAnswer(one.bearerToken(), QByteArray(b'Hello World'))
    other.setBearerToken(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.bearerToken(), QByteArray(b'abcdefgh'))

  def test_set_user_name(self) -> None:
    """What 'setUserName' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setUserName(const QString &userName)
    one.setUserName('Hello World')
    self.assertAnswer(one.userName(), 'Hello World')
    other.setUserName('abcdefgh')
    self.assertAnswer(other.userName(), 'abcdefgh')

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setPassword(const QString &password)
    one.setPassword('Hello World')
    self.assertAnswer(one.password(), 'Hello World')
    other.setPassword('abcdefgh')
    self.assertAnswer(other.password(), 'abcdefgh')

  def test_set_transfer_timeout(self) -> None:
    """What 'setTransferTimeout' answers."""
    one, other = self.one, self.other
    #  void
    #      QNetworkRequestFactory::setTransferTimeout(std::chrono::millisecon
    #      ds timeout)
    one.setTransferTimeout(2)
    self.assertAnswer(one.transferTimeout(), 2)
    other.setTransferTimeout(3)
    self.assertAnswer(other.transferTimeout(), 3)

  def test_set_query_parameters(self) -> None:
    """What 'setQueryParameters' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setQueryParameters(const QUrlQuery
    #      &query)
    one.setQueryParameters(QUrlQuery('a=1&b=2&abcdefgh=x'))
    self.assertAnswer(one.queryParameters(), QUrlQuery('a=1&b=2&abcdefgh=x'))
    other.setQueryParameters(QUrlQuery('b=5'))
    self.assertAnswer(other.queryParameters(), QUrlQuery('b=5'))

  def test_set_priority(self) -> None:
    """What 'setPriority' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setPriority(QNetworkRequest::Priority
    #      priority)
    one.setPriority(QNetworkRequest.Priority.HighPriority)
    self.assertAnswer(one.priority(), QNetworkRequest.Priority.HighPriority)
    other.setPriority(QNetworkRequest.Priority.LowPriority)
    self.assertAnswer(other.priority(), QNetworkRequest.Priority.LowPriority)

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::setAttribute(QNetworkRequest::Attribute
    #      attribute, const QVariant &value)
    one.setAttribute(
        QNetworkRequest.Attribute.HttpReasonPhraseAttribute, QVariant(5))
    other.setAttribute(QNetworkRequest.Attribute.UserMax, QVariant('12'))

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QNetworkRequestFactory &reply)
    self.assertAnswer(
        self.debugged(one),
        'QNetworkRequestFactory(baseUrl = QUrl("https://me@example.org:8080'
        '/a/b.txt?x=1&y=2#top"), headers = QHttpHeaders(), queryParameters '
        '= QList(), bearerToken = (empty), transferTimeout = 0ms, userName '
        '= (empty), password = (empty), SSL configuration is not set (defau'
        'lt)) ')
    self.assertAnswer(
        self.debugged(other),
        'QNetworkRequestFactory(baseUrl = QUrl(""), headers = QHttpHeaders('
        '), queryParameters = QList(), bearerToken = (empty), transferTimeo'
        'ut = 0ms, userName = (empty), password = (empty), SSL configuratio'
        'n is not set (default)) ')

  def test_made(self) -> None:
    """What a new QNetworkRequestFactory answers."""
    one, other = self.one, self.other
    #  QNetworkRequestFactory::QNetworkRequestFactory()
    made = QNetworkRequestFactory()
    self.assertAnswer(made.baseUrl(), QUrl())
    #  QNetworkRequestFactory::QNetworkRequestFactory(const QUrl &baseUrl)
    made = QNetworkRequestFactory(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QNetworkRequestFactory(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(made.baseUrl(), QUrl('file:///home/me/notes.txt'))
    #  QNetworkRequestFactory::QNetworkRequestFactory(const
    #      QNetworkRequestFactory &other)
    made = QNetworkRequestFactory(other)
    self.assertAnswer(made.baseUrl(), QUrl())
    made = QNetworkRequestFactory(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::swap(QNetworkRequestFactory &other)
    one.swap(other)
    self.assertAnswer(one.baseUrl(), QUrl())
    other.swap(one)

  def test_clear_common_headers(self) -> None:
    """What 'clearCommonHeaders' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearCommonHeaders()
    one.clearCommonHeaders()
    other.clearCommonHeaders()

  def test_clear_bearer_token(self) -> None:
    """What 'clearBearerToken' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearBearerToken()
    one.clearBearerToken()
    other.clearBearerToken()

  def test_clear_user_name(self) -> None:
    """What 'clearUserName' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearUserName()
    one.clearUserName()
    other.clearUserName()

  def test_clear_password(self) -> None:
    """What 'clearPassword' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearPassword()
    one.clearPassword()
    other.clearPassword()

  def test_clear_query_parameters(self) -> None:
    """What 'clearQueryParameters' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearQueryParameters()
    one.clearQueryParameters()
    other.clearQueryParameters()

  def test_clear_attribute(self) -> None:
    """What 'clearAttribute' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearAttribute(QNetworkRequest::Attribute
    #      attribute)
    one.clearAttribute(QNetworkRequest.Attribute.HttpReasonPhraseAttribute)
    other.clearAttribute(QNetworkRequest.Attribute.UserMax)

  def test_clear_attributes(self) -> None:
    """What 'clearAttributes' answers."""
    one, other = self.one, self.other
    #  void QNetworkRequestFactory::clearAttributes()
    one.clearAttributes()
    other.clearAttributes()
