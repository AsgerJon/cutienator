"""
TestQMetaObject asks each function of QMetaObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QGenericArgument
from cutienator.QtCore import QGenericReturnArgument, QMetaMethod
from cutienator.QtCore import QMetaObject, QObject, Qt

from tests.charon_test import CharonTest


class TestQMetaObject(CharonTest):
  """The functions of QMetaObject."""


  def test_check_connect_args(self) -> None:
    """What 'checkConnectArgs' answers."""
    #  bool QMetaObject::checkConnectArgs(const QMetaMethod &signal, const
    #      QMetaMethod &method)
    self.assertAnswer(
        QMetaObject.checkConnectArgs(QMetaMethod(), QMetaMethod()), False)
    self.assertAnswer(
        QMetaObject.checkConnectArgs(QMetaMethod(), QMetaMethod()), False)
    self.assertAnswer(
        QMetaObject.checkConnectArgs(QMetaMethod(), QMetaMethod()), False)
    self.assertAnswer(
        QMetaObject.checkConnectArgs(QMetaMethod(), QMetaMethod()), False)

  def test_normalized_signature(self) -> None:
    """What 'normalizedSignature' answers."""
    #  QByteArray QMetaObject::normalizedSignature(const char *method)
    self.assertAnswer(
        QMetaObject.normalizedSignature('Hello World'),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        QMetaObject.normalizedSignature('abcdefgh'), QByteArray(b'abcdefgh'))

  def test_normalized_type(self) -> None:
    """What 'normalizedType' answers."""
    #  QByteArray QMetaObject::normalizedType(const char *type)
    self.assertAnswer(
        QMetaObject.normalizedType('Hello World'),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        QMetaObject.normalizedType('abcdefgh'), QByteArray(b'abcdefgh'))

  def test_disconnect(self) -> None:
    """What 'disconnect' answers."""
    #  bool QMetaObject::disconnect(const QObject *sender, int signal_index,
    #      const QObject *receiver, int method_index)
    sender = QObject()
    receiver = QObject()
    self.assertAnswer(QMetaObject.disconnect(sender, 2, receiver, 3), False)
    sender2 = QObject()
    receiver2 = QObject()
    self.assertAnswer(
        QMetaObject.disconnect(sender2, 3, receiver2, 5), False)
    sender3 = QObject()
    receiver3 = QObject()
    self.assertAnswer(
        QMetaObject.disconnect(sender3, 5, receiver3, 7), False)
    sender4 = QObject()
    receiver4 = QObject()
    self.assertAnswer(
        QMetaObject.disconnect(sender4, 7, receiver4, 2), False)

  def test_disconnect_one(self) -> None:
    """What 'disconnectOne' answers."""
    #  bool QMetaObject::disconnectOne(const QObject *sender, int
    #      signal_index, const QObject *receiver, int method_index)
    sender = QObject()
    receiver = QObject()
    self.assertAnswer(
        QMetaObject.disconnectOne(sender, 2, receiver, 3), False)
    sender2 = QObject()
    receiver2 = QObject()
    self.assertAnswer(
        QMetaObject.disconnectOne(sender2, 3, receiver2, 5), False)
    sender3 = QObject()
    receiver3 = QObject()
    self.assertAnswer(
        QMetaObject.disconnectOne(sender3, 5, receiver3, 7), False)
    sender4 = QObject()
    receiver4 = QObject()
    self.assertAnswer(
        QMetaObject.disconnectOne(sender4, 7, receiver4, 2), False)

  def test_invoke_method(self) -> None:
    """What 'invokeMethod' answers."""
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      Qt::ConnectionType a2, QGenericReturnArgument ret,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9)
    obj = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj,
            'Hello World',
            Qt.ConnectionType.DirectConnection,
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj2 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj2,
            'abcdefgh',
            Qt.ConnectionType.SingleShotConnection,
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj3 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj3,
            'x=1; y=2',
            Qt.ConnectionType.BlockingQueuedConnection,
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj4 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj4,
            'Hello World',
            Qt.ConnectionType.QueuedConnection,
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      QGenericReturnArgument ret, QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9)
    obj5 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj5,
            'Hello World',
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj6 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj6,
            'abcdefgh',
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj7 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj7,
            'x=1; y=2',
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj8 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj8,
            'Hello World',
            QGenericReturnArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      Qt::ConnectionType type, QGenericArgument val0, QGenericArgument
    #      val1, QGenericArgument val2, QGenericArgument val3,
    #      QGenericArgument val4, QGenericArgument val5, QGenericArgument
    #      val6, QGenericArgument val7, QGenericArgument val8,
    #      QGenericArgument val9)
    obj9 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj9,
            'Hello World',
            Qt.ConnectionType.DirectConnection,
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj10 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj10,
            'abcdefgh',
            Qt.ConnectionType.SingleShotConnection,
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj11 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj11,
            'x=1; y=2',
            Qt.ConnectionType.BlockingQueuedConnection,
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj12 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj12,
            'Hello World',
            Qt.ConnectionType.QueuedConnection,
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9)
    obj13 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj13,
            'Hello World',
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj14 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj14,
            'abcdefgh',
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj15 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj15,
            'x=1; y=2',
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
    obj16 = QObject()
    self.assertAnswer(
        QMetaObject.invokeMethod(
            obj16,
            'Hello World',
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()),
        False)
