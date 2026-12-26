"""
TestQQmlContext asks each function of QQmlContext what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QUrl, QVariant
from cutienator.QtQml import QQmlContext, QQmlEngine

from tests.charon_test import CharonTest


class TestQQmlContext(CharonTest):
  """The functions of QQmlContext."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlContext(QQmlEngine())
    self.other = QQmlContext(QQmlEngine())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlContext::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlContext.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QQmlContext.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlContext.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlContext.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlContext::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlContext::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QQmlEngine *QQmlContext::engine() const
    self.assertIs(type(one.engine()), QQmlEngine)
    self.assertIs(type(other.engine()), QQmlEngine)

  def test_parent_context(self) -> None:
    """What 'parentContext' answers."""
    one, other = self.one, self.other
    #  QQmlContext *QQmlContext::parentContext() const
    self.assertIs(type(one.parentContext()), QQmlContext)
    self.assertIs(type(other.parentContext()), QQmlContext)

  def test_child_contexts(self) -> None:
    """What 'childContexts' answers."""
    one, other = self.one, self.other
    #  QList<QQmlContext *> QQmlContext::childContexts() const
    self.assertEqual(len(one.childContexts()), 0)
    self.assertEqual(len(other.childContexts()), 0)

  def test_context_object(self) -> None:
    """What 'contextObject' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlContext::contextObject() const
    self.assertIsNone(one.contextObject())
    self.assertIsNone(other.contextObject())

  def test_context_property(self) -> None:
    """What 'contextProperty' answers."""
    one, other = self.one, self.other
    #  QVariant QQmlContext::contextProperty(const QString &a0) const
    self.assertAnswer(one.contextProperty('Hello World'), QVariant())
    self.assertAnswer(other.contextProperty('abcdefgh'), QVariant())

  def test_name_for_object(self) -> None:
    """What 'nameForObject' answers."""
    one, other = self.one, self.other
    #  QString QQmlContext::nameForObject(const QObject *a0) const
    a0 = QObject()
    self.assertAnswer(one.nameForObject(a0), '')
    a02 = QObject()
    self.assertAnswer(other.nameForObject(a02), '')

  def test_object_for_name(self) -> None:
    """What 'objectForName' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlContext::objectForName(const QString &a0) const
    self.assertIsNone(one.objectForName('Hello World'))
    self.assertIsNone(other.objectForName('abcdefgh'))

  def test_find_object_recursively(self) -> None:
    """What 'findObjectRecursively' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlContext::findObjectRecursively(const QString &id) const
    self.assertIsNone(one.findObjectRecursively('Hello World'))
    self.assertIsNone(other.findObjectRecursively('abcdefgh'))

  def test_find_objects_recursively(self) -> None:
    """What 'findObjectsRecursively' answers."""
    one, other = self.one, self.other
    #  QList<QObject *> QQmlContext::findObjectsRecursively(const QString
    #      &id) const
    self.assertEqual(len(one.findObjectsRecursively('Hello World')), 0)
    self.assertEqual(len(other.findObjectsRecursively('abcdefgh')), 0)

  def test_resolved_url(self) -> None:
    """What 'resolvedUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QQmlContext::resolvedUrl(const QUrl &a0) const
    self.assertAnswer(
        one.resolvedUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.resolvedUrl(QUrl('file:///home/me/notes.txt')),
        QUrl('file:///home/me/notes.txt'))

  def test_base_url(self) -> None:
    """What 'baseUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QQmlContext::baseUrl() const
    self.assertAnswer(one.baseUrl(), QUrl())
    self.assertAnswer(other.baseUrl(), QUrl())

  def test_set_context_object(self) -> None:
    """What 'setContextObject' answers."""
    one, other = self.one, self.other
    #  void QQmlContext::setContextObject(QObject *a0)
    a0 = QObject()
    one.setContextObject(a0)
    a02 = QObject()
    other.setContextObject(a02)

  def test_set_context_property(self) -> None:
    """What 'setContextProperty' answers."""
    one, other = self.one, self.other
    #  void QQmlContext::setContextProperty(const QString &a0, QObject *a1)
    a1 = QObject()
    one.setContextProperty('Hello World', a1)
    a12 = QObject()
    other.setContextProperty('abcdefgh', a12)
    #  void QQmlContext::setContextProperty(const QString &a0, const QVariant
    #      &a1)
    one.setContextProperty('Hello World', QVariant(5))
    other.setContextProperty('abcdefgh', QVariant('12'))

  def test_set_base_url(self) -> None:
    """What 'setBaseUrl' answers."""
    one, other = self.one, self.other
    #  void QQmlContext::setBaseUrl(const QUrl &a0)
    one.setBaseUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.baseUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setBaseUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.baseUrl(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QQmlContext answers."""
    #  QQmlContext::QQmlContext(QQmlEngine *parent, QObject *objParent)
    parent5 = QQmlEngine()
    objParent = QObject()
    made = QQmlContext(parent5, objParent)
    parent6 = QQmlEngine()
    objParent2 = QObject()
    made = QQmlContext(parent6, objParent2)
    parent7 = QQmlEngine()
    made = QQmlContext(parent7)
    #  QQmlContext::QQmlContext(QQmlContext *parent, QObject *objParent)
    parent8 = QQmlContext(QQmlEngine())
    objParent3 = QObject()
    made = QQmlContext(parent8, objParent3)
    parent9 = QQmlContext(QQmlEngine())
    objParent4 = QObject()
    made = QQmlContext(parent9, objParent4)
    parent10 = QQmlContext(QQmlEngine())
    made = QQmlContext(parent10)

class TestQQmlContextOfQt(TestQQmlContext):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
