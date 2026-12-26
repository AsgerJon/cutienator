"""
TestQMetaObject asks each function of QMetaObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QGenericArgument
from cutienator.QtCore import QGenericReturnArgument, QList, QMetaClassInfo
from cutienator.QtCore import QMetaEnum, QMetaMethod, QMetaObject
from cutienator.QtCore import QMetaProperty, QMetaType, QObject, QTimer
from cutienator.QtCore import QVariant, Qt

from tests.charon_test import CharonTest


class TestQMetaObject(CharonTest):
  """The functions of QMetaObject."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QTimer()
    otherHolder = self.otherHolder = QTimer()
    self.one = oneHolder.metaObject()
    self.other = otherHolder.metaObject()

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

  def test_class_name(self) -> None:
    """What 'className' answers."""
    one, other = self.one, self.other
    #  const char *QMetaObject::className() const
    self.assertAnswer(one.className(), 'QTimer')
    self.assertAnswer(other.className(), 'QTimer')

  def test_super_class(self) -> None:
    """What 'superClass' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMetaObject::superClass() const
    self.assertIsNotNone(one.superClass())
    self.assertIsNotNone(other.superClass())

  def test_cast(self) -> None:
    """What 'cast' answers."""
    one, other = self.one, self.other
    #  QObject *QMetaObject::cast(QObject *obj) const
    obj = QObject()
    self.assertIsNone(one.cast(obj))
    obj2 = QObject()
    self.assertIsNone(other.cast(obj2))

  def test_tr(self) -> None:
    """What 'tr' answers."""
    one, other = self.one, self.other
    #  QString QMetaObject::tr(const char *s, const char *c, int n) const
    self.assertAnswer(one.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(other.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(one.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_method_offset(self) -> None:
    """What 'methodOffset' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::methodOffset() const
    self.assertAnswer(one.methodOffset(), 4)
    self.assertAnswer(other.methodOffset(), 4)

  def test_enumerator_offset(self) -> None:
    """What 'enumeratorOffset' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::enumeratorOffset() const
    self.assertAnswer(one.enumeratorOffset(), 0)
    self.assertAnswer(other.enumeratorOffset(), 0)

  def test_property_offset(self) -> None:
    """What 'propertyOffset' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::propertyOffset() const
    self.assertAnswer(one.propertyOffset(), 1)
    self.assertAnswer(other.propertyOffset(), 1)

  def test_class_info_offset(self) -> None:
    """What 'classInfoOffset' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::classInfoOffset() const
    self.assertAnswer(one.classInfoOffset(), 0)
    self.assertAnswer(other.classInfoOffset(), 0)

  def test_constructor_count(self) -> None:
    """What 'constructorCount' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::constructorCount() const
    self.assertAnswer(one.constructorCount(), 0)
    self.assertAnswer(other.constructorCount(), 0)

  def test_method_count(self) -> None:
    """What 'methodCount' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::methodCount() const
    self.assertAnswer(one.methodCount(), 8)
    self.assertAnswer(other.methodCount(), 8)

  def test_enumerator_count(self) -> None:
    """What 'enumeratorCount' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::enumeratorCount() const
    self.assertAnswer(one.enumeratorCount(), 0)
    self.assertAnswer(other.enumeratorCount(), 0)

  def test_property_count(self) -> None:
    """What 'propertyCount' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::propertyCount() const
    self.assertAnswer(one.propertyCount(), 6)
    self.assertAnswer(other.propertyCount(), 6)

  def test_class_info_count(self) -> None:
    """What 'classInfoCount' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::classInfoCount() const
    self.assertAnswer(one.classInfoCount(), 0)
    self.assertAnswer(other.classInfoCount(), 0)

  def test_index_of_constructor(self) -> None:
    """What 'indexOfConstructor' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfConstructor(const char *constructor) const
    self.assertAnswer(one.indexOfConstructor('Hello World'), -1)
    self.assertAnswer(other.indexOfConstructor('abcdefgh'), -1)

  def test_index_of_method(self) -> None:
    """What 'indexOfMethod' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfMethod(const char *method) const
    self.assertAnswer(one.indexOfMethod('Hello World'), -1)
    self.assertAnswer(other.indexOfMethod('abcdefgh'), -1)

  def test_index_of_signal(self) -> None:
    """What 'indexOfSignal' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfSignal(const char *signal) const
    self.assertAnswer(one.indexOfSignal('Hello World'), -1)
    self.assertAnswer(other.indexOfSignal('abcdefgh'), -1)

  def test_index_of_slot(self) -> None:
    """What 'indexOfSlot' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfSlot(const char *slot) const
    self.assertAnswer(one.indexOfSlot('Hello World'), -1)
    self.assertAnswer(other.indexOfSlot('abcdefgh'), -1)

  def test_index_of_enumerator(self) -> None:
    """What 'indexOfEnumerator' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfEnumerator(const char *name) const
    self.assertAnswer(one.indexOfEnumerator('Hello World'), -1)
    self.assertAnswer(other.indexOfEnumerator('abcdefgh'), -1)

  def test_index_of_property(self) -> None:
    """What 'indexOfProperty' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfProperty(const char *name) const
    self.assertAnswer(one.indexOfProperty('Hello World'), -1)
    self.assertAnswer(other.indexOfProperty('abcdefgh'), -1)

  def test_index_of_class_info(self) -> None:
    """What 'indexOfClassInfo' answers."""
    one, other = self.one, self.other
    #  int QMetaObject::indexOfClassInfo(const char *name) const
    self.assertAnswer(one.indexOfClassInfo('Hello World'), -1)
    self.assertAnswer(other.indexOfClassInfo('abcdefgh'), -1)

  def test_constructor(self) -> None:
    """What 'constructor' answers."""
    one, other = self.one, self.other
    #  QMetaMethod QMetaObject::constructor(int index) const
    given = one.constructor(2)
    self.assertIs(type(given), QMetaMethod)
    given = other.constructor(3)
    self.assertIs(type(given), QMetaMethod)

  def test_method(self) -> None:
    """What 'method' answers."""
    one, other = self.one, self.other
    #  QMetaMethod QMetaObject::method(int index) const
    given = one.method(2)
    self.assertIs(type(given), QMetaMethod)
    self.assertAnswer(
        given.methodSignature(), QByteArray(b'objectNameChanged(QString)'))
    self.assertAnswer(given.name(), QByteArray(b'objectNameChanged'))
    self.assertAnswer(given.typeName(), 'void')
    self.assertAnswer(given.returnType(), 43)
    self.assertAnswer(given.returnMetaType(), QMetaType.fromName(b'void'))
    self.assertAnswer(given.parameterCount(), 1)
    self.assertAnswer(
        given.parameterTypes(), QList[QByteArray]([QByteArray(b'QString')]))
    self.assertAnswer(
        given.parameterNames(),
        QList[QByteArray]([QByteArray(b'objectName')]))
    self.assertAnswer(given.tag(), '')
    self.assertAnswer(given.access(), QMetaMethod.Access.Public)
    self.assertAnswer(given.methodType(), QMetaMethod.MethodType.Signal)
    self.assertAnswer(given.methodIndex(), 2)
    self.assertAnswer(given.relativeMethodIndex(), 2)
    self.assertAnswer(given.isValid(), True)
    given = other.method(3)
    self.assertIs(type(given), QMetaMethod)
    self.assertAnswer(given.methodSignature(), QByteArray(b'deleteLater()'))
    self.assertAnswer(given.name(), QByteArray(b'deleteLater'))
    self.assertAnswer(given.typeName(), 'void')
    self.assertAnswer(given.returnType(), 43)
    self.assertAnswer(given.returnMetaType(), QMetaType.fromName(b'void'))
    self.assertAnswer(given.tag(), '')
    self.assertAnswer(given.access(), QMetaMethod.Access.Public)
    self.assertAnswer(given.methodType(), QMetaMethod.MethodType.Slot)
    self.assertAnswer(given.methodIndex(), 3)
    self.assertAnswer(given.relativeMethodIndex(), 3)
    self.assertAnswer(given.isValid(), True)

  def test_enumerator(self) -> None:
    """What 'enumerator' answers."""
    one, other = self.one, self.other
    #  QMetaEnum QMetaObject::enumerator(int index) const
    given = one.enumerator(2)
    self.assertIs(type(given), QMetaEnum)
    given = other.enumerator(3)
    self.assertIs(type(given), QMetaEnum)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QMetaProperty QMetaObject::property(int index) const
    given = one.property(2)
    self.assertIs(type(given), QMetaProperty)
    self.assertAnswer(given.name(), 'interval')
    self.assertAnswer(given.typeName(), 'int')
    self.assertAnswer(given.type(), QVariant.Type.Int)
    self.assertAnswer(given.userType(), 2)
    self.assertAnswer(given.typeId(), 2)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(given.propertyIndex(), 2)
    self.assertAnswer(given.relativePropertyIndex(), 1)
    self.assertAnswer(given.isReadable(), True)
    self.assertAnswer(given.isWritable(), True)
    self.assertAnswer(given.isDesignable(), True)
    self.assertAnswer(given.isScriptable(), True)
    self.assertAnswer(given.isStored(), True)
    self.assertAnswer(given.isBindable(), True)
    self.assertAnswer(given.hasStdCppSet(), True)
    self.assertAnswer(given.isValid(), True)
    given = other.property(3)
    self.assertIs(type(given), QMetaProperty)
    self.assertAnswer(given.name(), 'remainingTime')
    self.assertAnswer(given.typeName(), 'int')
    self.assertAnswer(given.type(), QVariant.Type.Int)
    self.assertAnswer(given.userType(), 2)
    self.assertAnswer(given.typeId(), 2)
    self.assertAnswer(given.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(given.propertyIndex(), 3)
    self.assertAnswer(given.relativePropertyIndex(), 2)
    self.assertAnswer(given.isReadable(), True)
    self.assertAnswer(given.isDesignable(), True)
    self.assertAnswer(given.isScriptable(), True)
    self.assertAnswer(given.isStored(), True)
    self.assertAnswer(given.isValid(), True)

  def test_class_info(self) -> None:
    """What 'classInfo' answers."""
    one, other = self.one, self.other
    #  QMetaClassInfo QMetaObject::classInfo(int index) const
    given = one.classInfo(2)
    self.assertIs(type(given), QMetaClassInfo)
    given = other.classInfo(3)
    self.assertIs(type(given), QMetaClassInfo)

  def test_user_property(self) -> None:
    """What 'userProperty' answers."""
    one, other = self.one, self.other
    #  QMetaProperty QMetaObject::userProperty() const
    given = one.userProperty()
    self.assertIs(type(given), QMetaProperty)
    given = other.userProperty()
    self.assertIs(type(given), QMetaProperty)

  def test_new_instance(self) -> None:
    """What 'newInstance' answers."""
    one, other = self.one, self.other
    #  QObject *QMetaObject::newInstance(QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9) const
    self.assertIsNone(
        one.newInstance(
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()))
    self.assertIsNone(
        other.newInstance(
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument(),
            QGenericArgument()))

  def test_made(self) -> None:
    """What a new QMetaObject answers."""
    one, other = self.one, self.other
    #  QMetaObject::QMetaObject(const QMetaObject &other)
    made = QMetaObject(other)
    made = QMetaObject(one)
