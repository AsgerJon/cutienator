"""
TestQAbstractDataProxy asks each function of QAbstractDataProxy what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDataVisualization import QAbstractDataProxy, QBarDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractDataProxy(CharonTest):
  """The functions of QAbstractDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarDataProxy()
    self.other = QBarDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractDataProxy::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractDataProxy.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractDataProxy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  DataType QAbstractDataProxy::type() const
    self.assertAnswer(one.type(), QAbstractDataProxy.DataType.DataTypeBar)
    self.assertAnswer(other.type(), QAbstractDataProxy.DataType.DataTypeBar)
