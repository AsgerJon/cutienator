"""
TestQQmlFileSelector asks each function of QQmlFileSelector what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QFileSelector, QObject
from cutienator.QtCore import QStringList
from cutienator.QtQml import QQmlEngine, QQmlFileSelector

from tests.charon_test import CharonTest


class TestQQmlFileSelector(CharonTest):
  """The functions of QQmlFileSelector."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlFileSelector(QQmlEngine())
    self.other = QQmlFileSelector(QQmlEngine())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlFileSelector::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlFileSelector.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlFileSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlFileSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlFileSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_get(self) -> None:
    """What 'get' answers."""
    #  QQmlFileSelector *QQmlFileSelector::get(QQmlEngine *a0)
    a0 = QQmlEngine()
    self.assertIsNone(QQmlFileSelector.get(a0))
    a02 = QQmlEngine()
    self.assertIsNone(QQmlFileSelector.get(a02))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlFileSelector::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_selector(self) -> None:
    """What 'selector' answers."""
    one, other = self.one, self.other
    #  QFileSelector *QQmlFileSelector::selector() const
    self.assertIs(type(one.selector()), QFileSelector)
    self.assertIs(type(other.selector()), QFileSelector)

  def test_set_selector(self) -> None:
    """What 'setSelector' answers."""
    one, other = self.one, self.other
    #  void QQmlFileSelector::setSelector(QFileSelector *selector)
    selector = QFileSelector()
    one.setSelector(selector)
    selector2 = QFileSelector()
    other.setSelector(selector2)

  def test_set_extra_selectors(self) -> None:
    """What 'setExtraSelectors' answers."""
    one, other = self.one, self.other
    #  void QQmlFileSelector::setExtraSelectors(const QStringList &strings)
    one.setExtraSelectors(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setExtraSelectors(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QQmlFileSelector answers."""
    #  QQmlFileSelector::QQmlFileSelector(QQmlEngine *engine, QObject
    #      *parent)
    engine3 = QQmlEngine()
    parent = QObject()
    made = QQmlFileSelector(engine3, parent)
    engine4 = QQmlEngine()
    parent2 = QObject()
    made = QQmlFileSelector(engine4, parent2)
    engine5 = QQmlEngine()
    made = QQmlFileSelector(engine5)
