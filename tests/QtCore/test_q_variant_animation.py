"""
TestQVariantAnimation asks each function of QVariantAnimation what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEasingCurve, QVariant, QVariantAnimation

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

  def test_set_start_value(self) -> None:
    """What 'setStartValue' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setStartValue(const QVariant &value)
    one.setStartValue(QVariant(5))
    self.assertAnswer(one.startValue(), QVariant(5))
    other.setStartValue(QVariant('12'))
    self.assertAnswer(other.startValue(), QVariant('12'))

  def test_set_end_value(self) -> None:
    """What 'setEndValue' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setEndValue(const QVariant &value)
    one.setEndValue(QVariant(5))
    self.assertAnswer(one.endValue(), QVariant(5))
    other.setEndValue(QVariant('12'))
    self.assertAnswer(other.endValue(), QVariant('12'))

  def test_set_key_value_at(self) -> None:
    """What 'setKeyValueAt' answers."""
    one, other = self.one, self.other
    #  void QVariantAnimation::setKeyValueAt(qreal step, const QVariant
    #      &value)
    one.setKeyValueAt(1.5, QVariant(5))
    other.setKeyValueAt(0.25, QVariant('12'))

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
    other.setEasingCurve(QEasingCurve(QEasingCurve.Type.OutBounce))
