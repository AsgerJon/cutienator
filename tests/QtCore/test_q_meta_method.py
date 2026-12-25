"""
TestQMetaMethod asks each function of QMetaMethod what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QGenericArgument
from cutienator.QtCore import QGenericReturnArgument, QList, QMetaMethod
from cutienator.QtCore import QMetaType, QObject, Qt

from tests.charon_test import CharonTest


class TestQMetaMethod(CharonTest):
  """The functions of QMetaMethod."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaMethod()
    self.other = QMetaMethod()

  def test_method_signature(self) -> None:
    """What 'methodSignature' answers."""
    one, other = self.one, self.other
    #  QByteArray QMetaMethod::methodSignature() const
    self.assertAnswer(one.methodSignature(), QByteArray(b''))
    self.assertAnswer(other.methodSignature(), QByteArray(b''))

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QByteArray QMetaMethod::name() const
    self.assertAnswer(one.name(), QByteArray(b''))
    self.assertAnswer(other.name(), QByteArray(b''))

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    one, other = self.one, self.other
    #  const char *QMetaMethod::typeName() const
    one.typeName()
    other.typeName()

  def test_return_type(self) -> None:
    """What 'returnType' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::returnType() const
    self.assertAnswer(one.returnType(), 0)
    self.assertAnswer(other.returnType(), 0)

  def test_return_meta_type(self) -> None:
    """What 'returnMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaMethod::returnMetaType() const
    self.assertAnswer(one.returnMetaType(), QMetaType())
    self.assertAnswer(other.returnMetaType(), QMetaType())

  def test_parameter_count(self) -> None:
    """What 'parameterCount' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::parameterCount() const
    self.assertAnswer(one.parameterCount(), 0)
    self.assertAnswer(other.parameterCount(), 0)

  def test_parameter_type(self) -> None:
    """What 'parameterType' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::parameterType(int index) const
    self.assertAnswer(one.parameterType(2), 0)
    self.assertAnswer(other.parameterType(3), 0)

  def test_parameter_meta_type(self) -> None:
    """What 'parameterMetaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QMetaMethod::parameterMetaType(int index) const
    self.assertAnswer(one.parameterMetaType(2), QMetaType())
    self.assertAnswer(other.parameterMetaType(3), QMetaType())

  def test_parameter_types(self) -> None:
    """What 'parameterTypes' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QMetaMethod::parameterTypes() const
    self.assertAnswer(one.parameterTypes(), QList[QByteArray]([]))
    self.assertAnswer(other.parameterTypes(), QList[QByteArray]([]))

  def test_parameter_type_name(self) -> None:
    """What 'parameterTypeName' answers."""
    one, other = self.one, self.other
    #  QByteArray QMetaMethod::parameterTypeName(int index) const
    self.assertAnswer(one.parameterTypeName(2), QByteArray(b''))
    self.assertAnswer(other.parameterTypeName(3), QByteArray(b''))

  def test_parameter_names(self) -> None:
    """What 'parameterNames' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QMetaMethod::parameterNames() const
    self.assertAnswer(one.parameterNames(), QList[QByteArray]([]))
    self.assertAnswer(other.parameterNames(), QList[QByteArray]([]))

  def test_tag(self) -> None:
    """What 'tag' answers."""
    one, other = self.one, self.other
    #  const char *QMetaMethod::tag() const
    one.tag()
    other.tag()

  def test_access(self) -> None:
    """What 'access' answers."""
    one, other = self.one, self.other
    #  Access QMetaMethod::access() const
    self.assertAnswer(one.access(), QMetaMethod.Access.Private)
    self.assertAnswer(other.access(), QMetaMethod.Access.Private)

  def test_method_type(self) -> None:
    """What 'methodType' answers."""
    one, other = self.one, self.other
    #  MethodType QMetaMethod::methodType() const
    self.assertAnswer(one.methodType(), QMetaMethod.MethodType.Method)
    self.assertAnswer(other.methodType(), QMetaMethod.MethodType.Method)

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::attributes() const
    self.assertAnswer(one.attributes(), 0)
    self.assertAnswer(other.attributes(), 0)

  def test_method_index(self) -> None:
    """What 'methodIndex' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::methodIndex() const
    self.assertAnswer(one.methodIndex(), -1)
    self.assertAnswer(other.methodIndex(), -1)

  def test_relative_method_index(self) -> None:
    """What 'relativeMethodIndex' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::relativeMethodIndex() const
    self.assertAnswer(one.relativeMethodIndex(), -1)
    self.assertAnswer(other.relativeMethodIndex(), -1)

  def test_revision(self) -> None:
    """What 'revision' answers."""
    one, other = self.one, self.other
    #  int QMetaMethod::revision() const
    self.assertAnswer(one.revision(), 0)
    self.assertAnswer(other.revision(), 0)

  def test_is_const(self) -> None:
    """What 'isConst' answers."""
    one, other = self.one, self.other
    #  bool QMetaMethod::isConst() const
    self.assertAnswer(one.isConst(), False)
    self.assertAnswer(other.isConst(), False)

  def test_enclosing_meta_object(self) -> None:
    """What 'enclosingMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMetaMethod::enclosingMetaObject() const
    self.assertIsNone(one.enclosingMetaObject())
    self.assertIsNone(other.enclosingMetaObject())

  def test_invoke(self) -> None:
    """What 'invoke' answers."""
    one, other = self.one, self.other
    #  bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    #      connectionType, QGenericReturnArgument returnValue,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9) const
    object = QObject()
    self.assertAnswer(
        one.invoke(
            object,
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
    object2 = QObject()
    self.assertAnswer(
        other.invoke(
            object2,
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
    object3 = QObject()
    self.assertAnswer(
        one.invoke(
            object3,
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
    object4 = QObject()
    self.assertAnswer(
        other.invoke(
            object4,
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
    #  bool QMetaMethod::invoke(QObject *object, QGenericReturnArgument
    #      returnValue, QGenericArgument val0, QGenericArgument val1,
    #      QGenericArgument val2, QGenericArgument val3, QGenericArgument
    #      val4, QGenericArgument val5, QGenericArgument val6,
    #      QGenericArgument val7, QGenericArgument val8, QGenericArgument
    #      val9) const
    object5 = QObject()
    self.assertAnswer(
        one.invoke(
            object5,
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
    object6 = QObject()
    self.assertAnswer(
        other.invoke(
            object6,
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
    object7 = QObject()
    self.assertAnswer(
        one.invoke(
            object7,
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
    object8 = QObject()
    self.assertAnswer(
        other.invoke(
            object8,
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
    #  bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    #      connectionType, QGenericArgument val0, QGenericArgument val1,
    #      QGenericArgument val2, QGenericArgument val3, QGenericArgument
    #      val4, QGenericArgument val5, QGenericArgument val6,
    #      QGenericArgument val7, QGenericArgument val8, QGenericArgument
    #      val9) const
    object9 = QObject()
    self.assertAnswer(
        one.invoke(
            object9,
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
    object10 = QObject()
    self.assertAnswer(
        other.invoke(
            object10,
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
    object11 = QObject()
    self.assertAnswer(
        one.invoke(
            object11,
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
    object12 = QObject()
    self.assertAnswer(
        other.invoke(
            object12,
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
    #  bool QMetaMethod::invoke(QObject *object, QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9) const
    object13 = QObject()
    self.assertAnswer(
        one.invoke(
            object13,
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
    object14 = QObject()
    self.assertAnswer(
        other.invoke(
            object14,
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
    object15 = QObject()
    self.assertAnswer(
        one.invoke(
            object15,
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
    object16 = QObject()
    self.assertAnswer(
        other.invoke(
            object16,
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

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMetaMethod::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMetaMethod &lhs, const QMetaMethod &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMetaMethod(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMetaMethod &lhs, const QMetaMethod &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMetaMethod(), False)

  def test_made(self) -> None:
    """What a new QMetaMethod answers."""
    one, other = self.one, self.other
    #  QMetaMethod::QMetaMethod()
    made = QMetaMethod()
    #  QMetaMethod::QMetaMethod(const QMetaMethod &other)
    made = QMetaMethod(other)
    made = QMetaMethod(one)
