"""
TestQObject asks each function of QObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QChildEvent, QEvent, QList
from cutienator.QtCore import QMetaMethod, QObject, QThread, QTimerEvent
from cutienator.QtCore import QVariant, Qt

from tests.charon_test import CharonTest


class TestQObject(CharonTest):
  """The functions of QObject."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QObject()
    self.other = QObject()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(QObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_disconnect(self) -> None:
    """What 'disconnect' answers."""
    one, other = self.one, self.other
    #  bool QObject::disconnect(const QObject *sender, const char *signal,
    #      const QObject *receiver, const char *member)
    self.assertAnswer(
        QObject.disconnect(other, 'Hello World', other, 'abcdefgh'), False)
    self.assertAnswer(
        QObject.disconnect(one, 'abcdefgh', one, 'x=1; y=2'), False)
    self.assertAnswer(
        QObject.disconnect(one, 'x=1; y=2', one, 'Hello World'), False)
    sender = QObject()
    receiver = QObject()
    self.assertAnswer(
        QObject.disconnect(sender, 'Hello World', receiver, 'abcdefgh'),
        False)
    #  bool QObject::disconnect(const QObject *sender, const QMetaMethod
    #      &signal, const QObject *receiver, const QMetaMethod &member)
    self.assertAnswer(
        QObject.disconnect(other, QMetaMethod(), other, QMetaMethod()),
        False)
    self.assertAnswer(
        QObject.disconnect(one, QMetaMethod(), one, QMetaMethod()), False)
    self.assertAnswer(
        QObject.disconnect(one, QMetaMethod(), one, QMetaMethod()), False)
    sender2 = QObject()
    receiver2 = QObject()
    self.assertAnswer(
        QObject.disconnect(sender2, QMetaMethod(), receiver2, QMetaMethod()),
        False)
    #  bool QObject::disconnect(const char *signal, const QObject *receiver,
    #      const char *member) const
    self.assertAnswer(
        one.disconnect('Hello World', other, 'abcdefgh'), False)
    self.assertAnswer(other.disconnect('abcdefgh', one, 'x=1; y=2'), False)
    self.assertAnswer(one.disconnect('x=1; y=2', one, 'Hello World'), False)
    receiver3 = QObject()
    self.assertAnswer(
        other.disconnect('Hello World', receiver3, 'abcdefgh'), False)
    self.assertAnswer(one.disconnect(), False)
    self.assertAnswer(one.disconnect('Hello World'), False)
    self.assertAnswer(one.disconnect('Hello World', other), False)
    #  bool QObject::disconnect(const QObject *receiver, const char *member)
    #      const
    self.assertAnswer(one.disconnect(other, 'Hello World'), False)
    self.assertAnswer(other.disconnect(one, 'abcdefgh'), False)
    self.assertAnswer(one.disconnect(one, 'x=1; y=2'), False)
    receiver4 = QObject()
    self.assertAnswer(other.disconnect(receiver4, 'Hello World'), False)
    self.assertAnswer(one.disconnect(other), False)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_object_name(self) -> None:
    """What 'objectName' answers."""
    one, other = self.one, self.other
    #  QString QObject::objectName() const
    self.assertAnswer(one.objectName(), '')
    self.assertAnswer(other.objectName(), '')

  def test_is_widget_type(self) -> None:
    """What 'isWidgetType' answers."""
    one, other = self.one, self.other
    #  bool QObject::isWidgetType() const
    self.assertAnswer(one.isWidgetType(), False)
    self.assertAnswer(other.isWidgetType(), False)

  def test_is_window_type(self) -> None:
    """What 'isWindowType' answers."""
    one, other = self.one, self.other
    #  bool QObject::isWindowType() const
    self.assertAnswer(one.isWindowType(), False)
    self.assertAnswer(other.isWindowType(), False)

  def test_is_quick_item_type(self) -> None:
    """What 'isQuickItemType' answers."""
    one, other = self.one, self.other
    #  bool QObject::isQuickItemType() const
    self.assertAnswer(one.isQuickItemType(), False)
    self.assertAnswer(other.isQuickItemType(), False)

  def test_is_qml_exposed(self) -> None:
    """What 'isQmlExposed' answers."""
    one, other = self.one, self.other
    #  bool QObject::isQmlExposed() const
    self.assertAnswer(one.isQmlExposed(), False)
    self.assertAnswer(other.isQmlExposed(), False)

  def test_signals_blocked(self) -> None:
    """What 'signalsBlocked' answers."""
    one, other = self.one, self.other
    #  bool QObject::signalsBlocked() const
    self.assertAnswer(one.signalsBlocked(), False)
    self.assertAnswer(other.signalsBlocked(), False)

  def test_thread(self) -> None:
    """What 'thread' answers."""
    one, other = self.one, self.other
    #  QThread *QObject::thread() const
    self.assertIs(type(one.thread()), QThread)
    self.assertIs(type(other.thread()), QThread)

  def test_children(self) -> None:
    """What 'children' answers."""
    one, other = self.one, self.other
    #  const QObjectList &QObject::children() const
    self.assertEqual(len(one.children()), 0)
    self.assertEqual(len(other.children()), 0)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QVariant QObject::property(const char *name) const
    self.assertAnswer(one.property('Hello World'), QVariant())
    self.assertAnswer(other.property('abcdefgh'), QVariant())

  def test_dynamic_property_names(self) -> None:
    """What 'dynamicPropertyNames' answers."""
    one, other = self.one, self.other
    #  QList<QByteArray> QObject::dynamicPropertyNames() const
    self.assertAnswer(one.dynamicPropertyNames(), QList[QByteArray]([]))
    self.assertAnswer(other.dynamicPropertyNames(), QList[QByteArray]([]))

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QObject *QObject::parent() const
    self.assertIsNone(one.parent())
    self.assertIsNone(other.parent())

  def test_inherits(self) -> None:
    """What 'inherits' answers."""
    one, other = self.one, self.other
    #  bool QObject::inherits(const char *classname) const
    self.assertAnswer(one.inherits('Hello World'), False)
    self.assertAnswer(other.inherits('abcdefgh'), False)
    self.assertAnswer(one.inherits('x=1; y=2'), False)
    self.assertAnswer(other.inherits('Hello World'), False)

  def test_sender(self) -> None:
    """What 'sender' answers."""
    one, other = self.one, self.other
    #  QObject *QObject::sender() const
    self.assertIsNone(one.sender())
    self.assertIsNone(other.sender())

  def test_sender_signal_index(self) -> None:
    """What 'senderSignalIndex' answers."""
    one, other = self.one, self.other
    #  int QObject::senderSignalIndex() const
    self.assertAnswer(one.senderSignalIndex(), -1)
    self.assertAnswer(other.senderSignalIndex(), -1)

  def test_receivers(self) -> None:
    """What 'receivers' answers."""
    one, other = self.one, self.other
    #  int QObject::receivers(const char *signal) const
    self.assertAnswer(one.receivers('Hello World'), 0)
    self.assertAnswer(other.receivers('abcdefgh'), 0)

  def test_is_signal_connected(self) -> None:
    """What 'isSignalConnected' answers."""
    one, other = self.one, self.other
    #  bool QObject::isSignalConnected(const QMetaMethod &signal) const
    self.assertAnswer(one.isSignalConnected(QMetaMethod()), False)
    self.assertAnswer(other.isSignalConnected(QMetaMethod()), False)
    self.assertAnswer(one.isSignalConnected(QMetaMethod()), False)
    self.assertAnswer(other.isSignalConnected(QMetaMethod()), False)

  def test_set_object_name(self) -> None:
    """What 'setObjectName' answers."""
    one, other = self.one, self.other
    #  void QObject::setObjectName(QAnyStringView name)
    one.setObjectName('Hello World')
    self.assertAnswer(one.objectName(), 'Hello World')
    other.setObjectName('abcdefgh')
    self.assertAnswer(other.objectName(), 'abcdefgh')

  def test_set_parent(self) -> None:
    """What 'setParent' answers."""
    one, other = self.one, self.other
    #  void QObject::setParent(QObject *parent)
    parent = QObject()
    one.setParent(parent)
    parent2 = QObject()
    other.setParent(parent2)

  def test_set_property(self) -> None:
    """What 'setProperty' answers."""
    one, other = self.one, self.other
    #  bool QObject::setProperty(const char *name, const QVariant &value)
    self.assertAnswer(one.setProperty('Hello World', QVariant(5)), False)
    self.assertAnswer(
        one.dynamicPropertyNames(),
        QList[QByteArray]([QByteArray(b'Hello World')]))
    self.assertAnswer(other.setProperty('abcdefgh', QVariant('12')), False)
    self.assertAnswer(
        other.dynamicPropertyNames(),
        QList[QByteArray]([QByteArray(b'abcdefgh')]))
    self.assertAnswer(one.setProperty('x=1; y=2', QVariant(2.5)), False)
    self.assertAnswer(
        one.dynamicPropertyNames(),
        QList[QByteArray](
            [QByteArray(b'Hello World'), QByteArray(b'x=1; y=2')]))
    self.assertAnswer(other.setProperty('Hello World', QVariant(5)), False)
    self.assertAnswer(
        other.dynamicPropertyNames(),
        QList[QByteArray](
            [QByteArray(b'abcdefgh'), QByteArray(b'Hello World')]))

  def test_made(self) -> None:
    """What a new QObject answers."""
    #  QObject::QObject(QObject *parent)
    parent = QObject()
    made = QObject(parent)
    parent2 = QObject()
    made = QObject(parent2)
    made = QObject()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QObject::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QObject::eventFilter(QObject *watched, QEvent *event)
    watched = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched, event), False)
    watched2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched2, event), False)
    watched3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched3, event), False)
    watched4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched4, event), False)

  def test_block_signals(self) -> None:
    """What 'blockSignals' answers."""
    one, other = self.one, self.other
    #  bool QObject::blockSignals(bool b)
    self.assertAnswer(one.blockSignals(True), False)
    self.assertAnswer(one.signalsBlocked(), True)
    self.assertAnswer(other.blockSignals(False), False)
    self.assertAnswer(one.blockSignals(True), True)
    self.assertAnswer(other.blockSignals(False), False)

  def test_start_timer(self) -> None:
    """What 'startTimer' answers."""
    one, other = self.one, self.other
    #  int QObject::startTimer(int interval, Qt::TimerType timerType)
    self.assertAnswer(one.startTimer(2, Qt.TimerType.CoarseTimer), 0)
    self.assertAnswer(other.startTimer(3, Qt.TimerType.VeryCoarseTimer), 0)
    self.assertAnswer(one.startTimer(2), 0)

  def test_kill_timer(self) -> None:
    """What 'killTimer' answers."""
    one, other = self.one, self.other
    #  void QObject::killTimer(int id)
    one.killTimer(2)
    other.killTimer(3)
    #  void QObject::killTimer(Qt::TimerId id)
    one.killTimer(Qt.TimerId(3))
    other.killTimer(Qt.TimerId(5))

  def test_install_event_filter(self) -> None:
    """What 'installEventFilter' answers."""
    one, other = self.one, self.other
    #  void QObject::installEventFilter(QObject *filterObj)
    filterObj = QObject()
    one.installEventFilter(filterObj)
    filterObj2 = QObject()
    other.installEventFilter(filterObj2)

  def test_remove_event_filter(self) -> None:
    """What 'removeEventFilter' answers."""
    one, other = self.one, self.other
    #  void QObject::removeEventFilter(QObject *obj)
    obj = QObject()
    one.removeEventFilter(obj)
    obj2 = QObject()
    other.removeEventFilter(obj2)

  def test_dump_object_tree(self) -> None:
    """What 'dumpObjectTree' answers."""
    one, other = self.one, self.other
    #  void QObject::dumpObjectTree() const
    one.dumpObjectTree()
    other.dumpObjectTree()

  def test_dump_object_info(self) -> None:
    """What 'dumpObjectInfo' answers."""
    one, other = self.one, self.other
    #  void QObject::dumpObjectInfo() const
    one.dumpObjectInfo()
    other.dumpObjectInfo()

  def test_binding_storage(self) -> None:
    """What 'bindingStorage' answers."""
    one, other = self.one, self.other
    #  QBindingStorage *QObject::bindingStorage()
    self.assertIsNotNone(one.bindingStorage())
    self.assertIsNotNone(other.bindingStorage())

  def test_destroyed(self) -> None:
    """What 'destroyed' answers."""
    one, other = self.one, self.other
    #  void QObject::destroyed(QObject *a0)
    a0 = QObject()
    self.assertEmits(one.destroyed, (a0,), (a0,))
    a02 = QObject()
    self.assertEmits(other.destroyed, (a02,), (a02,))

  def test_delete_later(self) -> None:
    """What 'deleteLater' answers."""
    one, other = self.one, self.other
    #  void QObject::deleteLater()
    one.deleteLater()
    other.deleteLater()

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QObject::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QObject::childEvent(QChildEvent *event)
    event = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(event)
    event = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(event)

  def test_custom_event(self) -> None:
    """What 'customEvent' answers."""
    one, other = self.one, self.other
    #  void QObject::customEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.customEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.customEvent(event)

  def test_connect_notify(self) -> None:
    """What 'connectNotify' answers."""
    one, other = self.one, self.other
    #  void QObject::connectNotify(const QMetaMethod &signal)
    one.connectNotify(QMetaMethod())
    other.connectNotify(QMetaMethod())

  def test_disconnect_notify(self) -> None:
    """What 'disconnectNotify' answers."""
    one, other = self.one, self.other
    #  void QObject::disconnectNotify(const QMetaMethod &signal)
    one.disconnectNotify(QMetaMethod())
    other.disconnectNotify(QMetaMethod())

class TestQObjectOfQt(TestQObject):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
