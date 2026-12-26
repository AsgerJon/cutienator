"""
TestQDBusServiceWatcher asks each function of QDBusServiceWatcher what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtDBus import QDBusConnection, QDBusServiceWatcher

from tests.charon_test import CharonTest


class TestQDBusServiceWatcher(CharonTest):
  """The functions of QDBusServiceWatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusServiceWatcher()
    self.other = QDBusServiceWatcher()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDBusServiceWatcher::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDBusServiceWatcher.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDBusServiceWatcher.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDBusServiceWatcher.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDBusServiceWatcher.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDBusServiceWatcher::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_watched_services(self) -> None:
    """What 'watchedServices' answers."""
    one, other = self.one, self.other
    #  QStringList QDBusServiceWatcher::watchedServices() const
    self.assertAnswer(one.watchedServices(), QStringList([]))
    self.assertAnswer(other.watchedServices(), QStringList([]))

  def test_watch_mode(self) -> None:
    """What 'watchMode' answers."""
    one, other = self.one, self.other
    #  WatchMode QDBusServiceWatcher::watchMode() const
    self.assertAnswer(
        one.watchMode(), QDBusServiceWatcher.WatchMode.WatchForOwnerChange)
    self.assertAnswer(
        other.watchMode(), QDBusServiceWatcher.WatchMode.WatchForOwnerChange)

  def test_connection(self) -> None:
    """What 'connection' answers."""
    one, other = self.one, self.other
    #  QDBusConnection QDBusServiceWatcher::connection() const
    given = one.connection()
    self.assertIs(type(given), QDBusConnection)
    self.assertAnswer(given.isConnected(), False)
    self.assertAnswer(given.baseService(), '')
    self.assertAnswer(given.name(), '')
    self.assertAnswer(
        given.connectionCapabilities(),
        QDBusConnection.ConnectionCapabilities(0))
    given = other.connection()
    self.assertIs(type(given), QDBusConnection)
    self.assertAnswer(given.isConnected(), False)
    self.assertAnswer(given.baseService(), '')
    self.assertAnswer(given.name(), '')
    self.assertAnswer(
        given.connectionCapabilities(),
        QDBusConnection.ConnectionCapabilities(0))

  def test_set_watched_services(self) -> None:
    """What 'setWatchedServices' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::setWatchedServices(const QStringList
    #      &services)
    one.setWatchedServices(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.watchedServices(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setWatchedServices(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.watchedServices(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_watch_mode(self) -> None:
    """What 'setWatchMode' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::setWatchMode(WatchMode mode)
    one.setWatchMode(QDBusServiceWatcher.WatchMode.WatchForRegistration)
    self.assertAnswer(
        one.watchMode(), QDBusServiceWatcher.WatchMode.WatchForRegistration)
    other.setWatchMode(QDBusServiceWatcher.WatchMode.WatchForOwnerChange)

  def test_set_connection(self) -> None:
    """What 'setConnection' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::setConnection(const QDBusConnection
    #      &connection)
    one.setConnection(QDBusConnection('Hello World'))
    other.setConnection(QDBusConnection('abcdefgh'))

  def test_made(self) -> None:
    """What a new QDBusServiceWatcher answers."""
    #  QDBusServiceWatcher::QDBusServiceWatcher(QObject *parent)
    parent = QObject()
    made = QDBusServiceWatcher(parent)
    parent2 = QObject()
    made = QDBusServiceWatcher(parent2)
    made = QDBusServiceWatcher()
    #  QDBusServiceWatcher::QDBusServiceWatcher(const QString &service, const
    #      QDBusConnection &connection, WatchMode watchMode, QObject *parent)
    parent3 = QObject()
    made = QDBusServiceWatcher(
        'Hello World',
        QDBusConnection('Hello World'),
        QDBusServiceWatcher.WatchMode.WatchForRegistration,
        parent3)
    self.assertAnswer(made.watchedServices(), QStringList(['Hello World']))
    self.assertAnswer(
        made.watchMode(), QDBusServiceWatcher.WatchMode.WatchForRegistration)
    parent4 = QObject()
    made = QDBusServiceWatcher(
        'abcdefgh',
        QDBusConnection('abcdefgh'),
        QDBusServiceWatcher.WatchMode.WatchForOwnerChange,
        parent4)
    self.assertAnswer(made.watchedServices(), QStringList(['abcdefgh']))
    made = QDBusServiceWatcher('Hello World', QDBusConnection('Hello World'))
    self.assertAnswer(made.watchedServices(), QStringList(['Hello World']))
    made = QDBusServiceWatcher(
        'Hello World',
        QDBusConnection('Hello World'),
        QDBusServiceWatcher.WatchMode.WatchForRegistration)
    self.assertAnswer(made.watchedServices(), QStringList(['Hello World']))
    self.assertAnswer(
        made.watchMode(), QDBusServiceWatcher.WatchMode.WatchForRegistration)

  def test_add_watched_service(self) -> None:
    """What 'addWatchedService' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::addWatchedService(const QString &newService)
    one.addWatchedService('Hello World')
    self.assertAnswer(one.watchedServices(), QStringList(['Hello World']))
    other.addWatchedService('abcdefgh')
    self.assertAnswer(other.watchedServices(), QStringList(['abcdefgh']))

  def test_service_registered(self) -> None:
    """What 'serviceRegistered' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::serviceRegistered(const QString &service)
    self.assertEmits(
        one.serviceRegistered, ('Hello World',), ('Hello World',))
    self.assertEmits(other.serviceRegistered, ('abcdefgh',), ('abcdefgh',))

  def test_service_unregistered(self) -> None:
    """What 'serviceUnregistered' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::serviceUnregistered(const QString &service)
    self.assertEmits(
        one.serviceUnregistered, ('Hello World',), ('Hello World',))
    self.assertEmits(other.serviceUnregistered, ('abcdefgh',), ('abcdefgh',))

  def test_service_owner_changed(self) -> None:
    """What 'serviceOwnerChanged' answers."""
    one, other = self.one, self.other
    #  void QDBusServiceWatcher::serviceOwnerChanged(const QString &service,
    #      const QString &oldOwner, const QString &newOwner)
    self.assertEmits(
        one.serviceOwnerChanged,
        ('Hello World', 'abcdefgh', 'x=1; y=2'),
        ('Hello World', 'abcdefgh', 'x=1; y=2'))
    self.assertEmits(
        other.serviceOwnerChanged,
        ('abcdefgh', 'x=1; y=2', 'Hello World'),
        ('abcdefgh', 'x=1; y=2', 'Hello World'))
