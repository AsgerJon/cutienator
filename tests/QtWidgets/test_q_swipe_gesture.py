"""
TestQSwipeGesture asks each function of QSwipeGesture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication, QSwipeGesture

from tests.charon_test import CharonTest


class TestQSwipeGesture(CharonTest):
  """The functions of QSwipeGesture."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSwipeGesture()
    self.other = QSwipeGesture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSwipeGesture::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSwipeGesture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSwipeGesture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSwipeGesture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSwipeGesture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSwipeGesture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_horizontal_direction(self) -> None:
    """What 'horizontalDirection' answers."""
    one, other = self.one, self.other
    #  SwipeDirection QSwipeGesture::horizontalDirection() const
    self.assertAnswer(
        one.horizontalDirection(), QSwipeGesture.SwipeDirection.Right)
    self.assertAnswer(
        other.horizontalDirection(), QSwipeGesture.SwipeDirection.Right)

  def test_vertical_direction(self) -> None:
    """What 'verticalDirection' answers."""
    one, other = self.one, self.other
    #  SwipeDirection QSwipeGesture::verticalDirection() const
    self.assertAnswer(
        one.verticalDirection(), QSwipeGesture.SwipeDirection.NoDirection)
    self.assertAnswer(
        other.verticalDirection(), QSwipeGesture.SwipeDirection.NoDirection)

  def test_swipe_angle(self) -> None:
    """What 'swipeAngle' answers."""
    one, other = self.one, self.other
    #  qreal QSwipeGesture::swipeAngle() const
    self.assertAnswer(one.swipeAngle(), 0.0)
    self.assertAnswer(other.swipeAngle(), 0.0)

  def test_set_swipe_angle(self) -> None:
    """What 'setSwipeAngle' answers."""
    one, other = self.one, self.other
    #  void QSwipeGesture::setSwipeAngle(qreal value)
    one.setSwipeAngle(1.5)
    self.assertAnswer(
        one.verticalDirection(), QSwipeGesture.SwipeDirection.Up)
    self.assertAnswer(one.swipeAngle(), 1.5)
    other.setSwipeAngle(0.25)
    self.assertAnswer(
        other.verticalDirection(), QSwipeGesture.SwipeDirection.Up)
    self.assertAnswer(other.swipeAngle(), 0.25)

  def test_made(self) -> None:
    """What a new QSwipeGesture answers."""
    #  QSwipeGesture::QSwipeGesture(QObject *parent)
    parent = QObject()
    made = QSwipeGesture(parent)
    parent2 = QObject()
    made = QSwipeGesture(parent2)
    made = QSwipeGesture()
