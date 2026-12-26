"""
TestQVariantAnimation asks each function of QVariantAnimation what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractAnimation, QEasingCurve, QEvent
from cutienator.QtCore import QObject, QVariant, QVariantAnimation

from tests.charon_test import CharonTest


class TestQVariantAnimation(CharonTest):
  """The functions of QVariantAnimation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVariantAnimation()
    self.other = QVariantAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVariantAnimation::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVariantAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVariantAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVariantAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVariantAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVariantAnimation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_start_value(self) -> None:
    """What 'startValue' answers."""
    one, other = self.one, self.other
    #  QVariant QVariantAnimation::startValue() const
    self.assertAnswer(one.startValue(), QVariant())
    self.assertAnswer(other.startValue(), QVariant())

  def test_end_value(self) -> None:
    """What 'endValue' answers."""
    one, other = self.one, self.other
    #  QVariant QVariantAnimation::endValue() const
    self.assertAnswer(one.endValue(), QVariant())
    self.assertAnswer(other.endValue(), QVariant())

  def test_key_value_at(self) -> None:
    """What 'keyValueAt' answers."""
    one, other = self.one, self.other
    #  QVariant QVariantAnimation::keyValueAt(qreal step) const
    self.assertAnswer(one.keyValueAt(1.5), QVariant())
    self.assertAnswer(other.keyValueAt(0.25), QVariant())

  def test_current_value(self) -> None:
    """What 'currentValue' answers."""
    one, other = self.one, self.other
    #  QVariant QVariantAnimation::currentValue() const
    self.assertAnswer(one.currentValue(), QVariant())
    self.assertAnswer(other.currentValue(), QVariant())

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  int QVariantAnimation::duration() const
    self.assertAnswer(one.duration(), 250)
    self.assertAnswer(other.duration(), 250)

  def test_easing_curve(self) -> None:
    """What 'easingCurve' answers."""
    one, other = self.one, self.other
    #  QEasingCurve QVariantAnimation::easingCurve() const
    self.assertAnswer(one.easingCurve(), QEasingCurve(QEasingCurve.Type(0)))
    self.assertAnswer(
        other.easingCurve(), QEasingCurve(QEasingCurve.Type(0)))

  def test_interpolated(self) -> None:
    """What 'interpolated' answers."""
    one, other = self.one, self.other
    #  QVariant QVariantAnimation::interpolated(const QVariant &from, const
    #      QVariant &to, qreal progress) const
    self.assertAnswer(
        one.interpolated(QVariant(5), QVariant('12'), 1.5), QVariant())
    self.assertAnswer(
        other.interpolated(QVariant('12'), QVariant(2.5), 0.25), QVariant())

  def test_set_start_value(self) -> None:
    """What 'setStartValue' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setStartValue(const QVariant &value)
    one.setStartValue(QVariant(5))
    self.assertAnswer(one.startValue(), QVariant(5))
    self.assertAnswer(one.keyValues(), [(0.0, QVariant(5))])
    other.setStartValue(QVariant('12'))
    self.assertAnswer(other.startValue(), QVariant('12'))
    self.assertAnswer(other.keyValues(), [(0.0, QVariant('12'))])

  def test_set_end_value(self) -> None:
    """What 'setEndValue' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setEndValue(const QVariant &value)
    one.setEndValue(QVariant(5))
    self.assertAnswer(one.endValue(), QVariant(5))
    self.assertAnswer(one.keyValues(), [(1.0, QVariant(5))])
    other.setEndValue(QVariant('12'))
    self.assertAnswer(other.endValue(), QVariant('12'))
    self.assertAnswer(other.keyValues(), [(1.0, QVariant('12'))])

  def test_set_key_value_at(self) -> None:
    """What 'setKeyValueAt' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setKeyValueAt(qreal step, const QVariant
    #      &value)
    one.setKeyValueAt(1.5, QVariant(5))
    other.setKeyValueAt(0.25, QVariant('12'))
    self.assertAnswer(other.keyValues(), [(0.25, QVariant('12'))])

  def test_set_duration(self) -> None:
    """What 'setDuration' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setDuration(int msecs)
    one.setDuration(2)
    self.assertAnswer(one.duration(), 2)
    self.assertAnswer(one.totalDuration(), 2)
    other.setDuration(3)
    self.assertAnswer(other.duration(), 3)
    self.assertAnswer(other.totalDuration(), 3)

  def test_set_easing_curve(self) -> None:
    """What 'setEasingCurve' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setEasingCurve(const QEasingCurve &easing)
    one.setEasingCurve(QEasingCurve(QEasingCurve.Type.InQuad))
    self.assertAnswer(one.easingCurve(), QEasingCurve(QEasingCurve.Type(1)))
    other.setEasingCurve(QEasingCurve(QEasingCurve.Type.OutBounce))
    self.assertAnswer(
        other.easingCurve(), QEasingCurve(QEasingCurve.Type(38)))

  def test_made(self) -> None:
    """What a new QVariantAnimation answers."""
    #  QVariantAnimation::QVariantAnimation(QObject *parent)
    parent = QObject()
    made = QVariantAnimation(parent)
    parent2 = QObject()
    made = QVariantAnimation(parent2)
    made = QVariantAnimation()

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::valueChanged(const QVariant &value)
    self.assertEmits(one.valueChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.valueChanged, (QVariant('12'),), (QVariant('12'),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QVariantAnimation::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_update_current_time(self) -> None:
    """What 'updateCurrentTime' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::updateCurrentTime(int a0)
    one.updateCurrentTime(2)
    other.updateCurrentTime(3)

  def test_update_state(self) -> None:
    """What 'updateState' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    one.updateState(
        QAbstractAnimation.State.Paused, QAbstractAnimation.State.Running)
    other.updateState(
        QAbstractAnimation.State.Running, QAbstractAnimation.State.Paused)

  def test_update_current_value(self) -> None:
    """What 'updateCurrentValue' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::updateCurrentValue(const QVariant &value)
    one.updateCurrentValue(QVariant(5))
    other.updateCurrentValue(QVariant('12'))

  def test_key_values(self) -> None:
    """What 'keyValues' answers."""
    one, other = self.one, self.other
    #  KeyValues QVariantAnimation::keyValues() const
    self.assertAnswer(one.keyValues(), [])
    self.assertAnswer(other.keyValues(), [])

class TestQVariantAnimationOfQt(TestQVariantAnimation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
