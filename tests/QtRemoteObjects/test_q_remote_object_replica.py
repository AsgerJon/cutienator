"""
TestQRemoteObjectReplica asks each function of QRemoteObjectReplica what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QMetaObject, QVariant
from cutienator.QtRemoteObjects import QRemoteObjectPendingCall
from cutienator.QtRemoteObjects import QRemoteObjectReplica

from tests.charon_test import CharonTest


class TestQRemoteObjectReplica(CharonTest):
  """The functions of QRemoteObjectReplica."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectReplica()
    self.other = QRemoteObjectReplica()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRemoteObjectReplica::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QRemoteObjectReplica.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRemoteObjectReplica.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRemoteObjectReplica.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRemoteObjectReplica.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRemoteObjectReplica::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_replica_valid(self) -> None:
    """What 'isReplicaValid' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectReplica::isReplicaValid() const
    self.assertAnswer(one.isReplicaValid(), False)
    self.assertAnswer(other.isReplicaValid(), False)

  def test_is_initialized(self) -> None:
    """What 'isInitialized' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectReplica::isInitialized() const
    self.assertAnswer(one.isInitialized(), False)
    self.assertAnswer(other.isInitialized(), False)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QRemoteObjectReplica::state() const
    self.assertAnswer(one.state(), QRemoteObjectReplica.State.Uninitialized)
    self.assertAnswer(
        other.state(), QRemoteObjectReplica.State.Uninitialized)

  def test_node(self) -> None:
    """What 'node' answers."""
    one, other = self.one, self.other
    #  QRemoteObjectNode *QRemoteObjectReplica::node() const
    self.assertIsNone(one.node())
    self.assertIsNone(other.node())

  def test_retrieve_properties(self) -> None:
    """What 'retrieveProperties' answers."""
    one, other = self.one, self.other
    #  QVariantList QRemoteObjectReplica::retrieveProperties(const QString
    #      &repName, const QByteArray &repSig) const
    self.assertAnswer(
        one.retrieveProperties('Hello World', QByteArray(b'Hello World')),
        QList[QVariant]([]))
    self.assertAnswer(
        other.retrieveProperties('abcdefgh', QByteArray(b'abcdefgh')),
        QList[QVariant]([]))

  def test_made(self) -> None:
    """What a new QRemoteObjectReplica answers."""
    #  QRemoteObjectReplica::QRemoteObjectReplica(ConstructorType t)
    made = QRemoteObjectReplica(
        QRemoteObjectReplica.ConstructorType.ConstructWithNode)
    made = QRemoteObjectReplica(
        QRemoteObjectReplica.ConstructorType.ConstructWithNode)
    made = QRemoteObjectReplica()

  def test_wait_for_source(self) -> None:
    """What 'waitForSource' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectReplica::waitForSource(int timeout)
    self.assertAnswer(one.waitForSource(2), False)
    self.assertAnswer(other.waitForSource(3), False)
    self.assertAnswer(one.waitForSource(5), False)
    self.assertAnswer(other.waitForSource(7), False)
    self.assertAnswer(one.waitForSource(), False)

  def test_initialized(self) -> None:
    """What 'initialized' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::initialized()
    self.assertEmits(one.initialized, (), ())
    self.assertEmits(other.initialized, (), ())

  def test_notified(self) -> None:
    """What 'notified' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::notified()
    self.assertEmits(one.notified, (), ())
    self.assertEmits(other.notified, (), ())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::stateChanged(State state, State oldState)
    self.assertEmits(
        one.stateChanged,
        (
            QRemoteObjectReplica.State.Default,
            QRemoteObjectReplica.State.SignatureMismatch),
        (
            QRemoteObjectReplica.State.Default,
            QRemoteObjectReplica.State.SignatureMismatch))
    self.assertEmits(
        other.stateChanged,
        (
            QRemoteObjectReplica.State.SignatureMismatch,
            QRemoteObjectReplica.State.Suspect),
        (
            QRemoteObjectReplica.State.SignatureMismatch,
            QRemoteObjectReplica.State.Suspect))

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::initialize()
    one.initialize()
    other.initialize()

  def test_send(self) -> None:
    """What 'send' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::send(QMetaObject::Call call, int index,
    #      const QVariantList &args)
    one.send(
        QMetaObject.Call.ReadProperty,
        2,
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    other.send(
        QMetaObject.Call.ConstructInPlace,
        3,
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))

  def test_send_with_reply(self) -> None:
    """What 'sendWithReply' answers."""
    one, other = self.one, self.other
    #  QRemoteObjectPendingCall
    #      QRemoteObjectReplica::sendWithReply(QMetaObject::Call call, int
    #      index, const QVariantList &args)
    given = one.sendWithReply(
        QMetaObject.Call.ReadProperty,
        2,
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertIs(type(given), QRemoteObjectPendingCall)
    given = other.sendWithReply(
        QMetaObject.Call.ConstructInPlace,
        3,
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertIs(type(given), QRemoteObjectPendingCall)

  def test_persist_properties(self) -> None:
    """What 'persistProperties' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectReplica::persistProperties(const QString &repName,
    #      const QByteArray &repSig, const QVariantList &props) const
    one.persistProperties(
        'Hello World',
        QByteArray(b'Hello World'),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    other.persistProperties(
        'abcdefgh',
        QByteArray(b'abcdefgh'),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))

class TestQRemoteObjectReplicaOfQt(TestQRemoteObjectReplica):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
