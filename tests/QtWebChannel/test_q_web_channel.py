"""
TestQWebChannel asks each function of QWebChannel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject
from cutienator.QtWebChannel import QWebChannel

from tests.charon_test import CharonTest


class TestQWebChannel(CharonTest):
  """The functions of QWebChannel."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebChannel()
    self.other = QWebChannel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWebChannel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWebChannel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWebChannel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWebChannel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWebChannel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWebChannel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_block_updates(self) -> None:
    """What 'blockUpdates' answers."""
    one, other = self.one, self.other
    #  bool QWebChannel::blockUpdates() const
    self.assertAnswer(one.blockUpdates(), False)
    self.assertAnswer(other.blockUpdates(), False)

  def test_property_update_interval(self) -> None:
    """What 'propertyUpdateInterval' answers."""
    one, other = self.one, self.other
    #  int QWebChannel::propertyUpdateInterval() const
    self.assertAnswer(one.propertyUpdateInterval(), 50)
    self.assertAnswer(other.propertyUpdateInterval(), 50)

  def test_set_block_updates(self) -> None:
    """What 'setBlockUpdates' answers."""
    one, other = self.one, self.other
    #  void QWebChannel::setBlockUpdates(bool block)
    one.setBlockUpdates(True)
    self.assertAnswer(one.blockUpdates(), True)
    other.setBlockUpdates(False)

  def test_set_property_update_interval(self) -> None:
    """What 'setPropertyUpdateInterval' answers."""
    one, other = self.one, self.other
    #  void QWebChannel::setPropertyUpdateInterval(int ms)
    one.setPropertyUpdateInterval(2)
    self.assertAnswer(one.propertyUpdateInterval(), 2)
    other.setPropertyUpdateInterval(3)
    self.assertAnswer(other.propertyUpdateInterval(), 3)

  def test_made(self) -> None:
    """What a new QWebChannel answers."""
    #  QWebChannel::QWebChannel(QObject *parent)
    parent = QObject()
    made = QWebChannel(parent)
    parent2 = QObject()
    made = QWebChannel(parent2)
    made = QWebChannel()

  def test_register_object(self) -> None:
    """What 'registerObject' answers."""
    one, other = self.one, self.other
    #  void QWebChannel::registerObject(const QString &id, QObject *object)
    object = QObject()
    one.registerObject('Hello World', object)
    object2 = QObject()
    other.registerObject('abcdefgh', object2)

  def test_deregister_object(self) -> None:
    """What 'deregisterObject' answers."""
    one, other = self.one, self.other
    #  void QWebChannel::deregisterObject(QObject *object)
    object = QObject()
    one.deregisterObject(object)
    object2 = QObject()
    other.deregisterObject(object2)

  def test_block_updates_changed(self) -> None:
    """What 'blockUpdatesChanged' answers."""
    one, other = self.one, self.other
    #  void QWebChannel::blockUpdatesChanged(bool block)
    self.assertEmits(one.blockUpdatesChanged, (True,), (True,))
    self.assertEmits(other.blockUpdatesChanged, (False,), (False,))
