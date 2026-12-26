"""
TestQPropertyAnimation asks each function of QPropertyAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractAnimation, QByteArray, QEvent, QObject
from cutienator.QtCore import QPropertyAnimation, QVariant

from tests.charon_test import CharonTest


class TestQPropertyAnimation(CharonTest):
  """The functions of QPropertyAnimation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPropertyAnimation()
    self.other = QPropertyAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPropertyAnimation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPropertyAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPropertyAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPropertyAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPropertyAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPropertyAnimation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target_object(self) -> None:
    """What 'targetObject' answers."""
    one, other = self.one, self.other
    #  QObject *QPropertyAnimation::targetObject() const
    self.assertIsNone(one.targetObject())
    self.assertIsNone(other.targetObject())

  def test_property_name(self) -> None:
    """What 'propertyName' answers."""
    one, other = self.one, self.other
    #  QByteArray QPropertyAnimation::propertyName() const
    self.assertAnswer(one.propertyName(), QByteArray(b''))
    self.assertAnswer(other.propertyName(), QByteArray(b''))

  def test_set_target_object(self) -> None:
    """What 'setTargetObject' answers."""
    one, other = self.one, self.other
    #  void QPropertyAnimation::setTargetObject(QObject *target)
    target = QObject()
    one.setTargetObject(target)
    target2 = QObject()
    other.setTargetObject(target2)

  def test_set_property_name(self) -> None:
    """What 'setPropertyName' answers."""
    one, other = self.one, self.other
    #  void QPropertyAnimation::setPropertyName(const QByteArray
    #      &propertyName)
    one.setPropertyName(QByteArray(b'Hello World'))
    self.assertAnswer(one.propertyName(), QByteArray(b'Hello World'))
    other.setPropertyName(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.propertyName(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QPropertyAnimation answers."""
    #  QPropertyAnimation::QPropertyAnimation(QObject *parent)
    parent = QObject()
    made = QPropertyAnimation(parent)
    parent2 = QObject()
    made = QPropertyAnimation(parent2)
    made = QPropertyAnimation()
    #  QPropertyAnimation::QPropertyAnimation(QObject *target, const
    #      QByteArray &propertyName, QObject *parent)
    target3 = QObject()
    parent3 = QObject()
    made = QPropertyAnimation(target3, QByteArray(b'Hello World'), parent3)
    self.assertAnswer(made.propertyName(), QByteArray(b'Hello World'))
    target4 = QObject()
    parent4 = QObject()
    made = QPropertyAnimation(target4, QByteArray(b'abcdefgh'), parent4)
    self.assertAnswer(made.propertyName(), QByteArray(b'abcdefgh'))
    target5 = QObject()
    made = QPropertyAnimation(target5, QByteArray(b'Hello World'))
    self.assertAnswer(made.propertyName(), QByteArray(b'Hello World'))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QPropertyAnimation::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_update_current_value(self) -> None:
    """What 'updateCurrentValue' answers."""
    one, other = self.one, self.other
    #  void QPropertyAnimation::updateCurrentValue(const QVariant &value)
    one.updateCurrentValue(QVariant(5))
    other.updateCurrentValue(QVariant('12'))

  def test_update_state(self) -> None:
    """What 'updateState' answers."""
    one, other = self.one, self.other
    #  void QPropertyAnimation::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    one.updateState(
        QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running)
    other.updateState(
        QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused)

class TestQPropertyAnimationOfQt(TestQPropertyAnimation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
