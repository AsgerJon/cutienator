"""
TestQObject asks each function of QObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject, QVariant, Qt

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

  def test_set_object_name(self) -> None:
    """What 'setObjectName' answers."""
    one, other = self.one, self.other
    #  void QObject::setObjectName(QAnyStringView name)
    one.setObjectName('Hello World')
    self.assertAnswer(one.objectName(), 'Hello World')
    other.setObjectName('abcdefgh')
    self.assertAnswer(other.objectName(), 'abcdefgh')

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
